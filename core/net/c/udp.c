// UDP datagrams for core/net/udp.pmr: pomar's std/net has TCP only, so this is the one place the OS socket API is
// touched. A socket is an int64_t (an fd, or a SOCKET on Windows) that never blocks. Addresses are IPv4, as a host
// order integer. Failures are negative and pmr_udp_error says why, on the calling thread.
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <winsock2.h>
#include <ws2tcpip.h>
#else
#define _GNU_SOURCE
#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <netinet/in.h>
#include <sys/socket.h>
#include <unistd.h>
#endif
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#if defined(_MSC_VER)
static __declspec(thread) char last_error[128];
#else
static __thread char last_error[128];
#endif

#ifdef _WIN32
typedef SOCKET sock_t;
static void remember_error(const char *op) {
	snprintf(last_error, sizeof last_error, "%s: winsock error %d", op, WSAGetLastError());
}
static int would_block(void) { return WSAGetLastError() == WSAEWOULDBLOCK; }
static int make_nonblocking(sock_t s) {
	u_long on = 1;
	return ioctlsocket(s, FIONBIO, &on);
}
static void close_sock(sock_t s) { closesocket(s); }
// A datagram longer than the buffer: Winsock fails the call with this but has filled the buffer, where BSD sockets
// cut the datagram silently.
static int truncated(void) { return WSAGetLastError() == WSAEMSGSIZE; }
// An earlier send found nobody listening, which Winsock reports on the next receive of the socket; it says nothing of
// the datagram being asked for.
static int stale_refusal(void) { return WSAGetLastError() == WSAECONNRESET; }
#ifndef SIO_UDP_CONNRESET
#define SIO_UDP_CONNRESET _WSAIOW(IOC_VENDOR, 12)
#endif
// Stops Winsock reporting those refusals at all; the receive's own check stays for a system that ignores this.
static void ignore_refusals(sock_t s) {
	DWORD off = 0, returned = 0;
	WSAIoctl(s, SIO_UDP_CONNRESET, &off, sizeof off, NULL, 0, &returned, NULL, NULL);
}
// Whether Winsock is up: it is started once, and its answer is kept.
static int start_winsock(void) {
	static volatile LONG state = 0;   // 0 not yet, 1 starting, 2 up, 3 failed
	if (InterlockedCompareExchange(&state, 1, 0) == 0) {
		WSADATA data;
		InterlockedExchange(&state, WSAStartup(MAKEWORD(2, 2), &data) == 0 ? 2 : 3);
	}
	while (state == 1) Sleep(0);
	return state == 2;
}
#else
typedef int sock_t;
static void remember_error(const char *op) { snprintf(last_error, sizeof last_error, "%s: %s", op, strerror(errno)); }
static int would_block(void) { return errno == EAGAIN || errno == EWOULDBLOCK; }
static int make_nonblocking(sock_t s) {
	int flags = fcntl(s, F_GETFL, 0);
	return flags < 0 ? -1 : fcntl(s, F_SETFL, flags | O_NONBLOCK);
}
static void close_sock(sock_t s) { close(s); }
// BSD sockets cut a datagram that is too long without saying so, and report no refusals of earlier sends.
static int truncated(void) { return 0; }
static int stale_refusal(void) { return 0; }
static void ignore_refusals(sock_t s) { (void)s; }
static int start_winsock(void) { return 1; }
#endif

const char *pmr_udp_error(void) { return last_error; }

// A socket bound to `address`:`port` (port 0: the OS picks one), or -1.
int64_t pmr_udp_open(uint32_t address, int64_t port) {
	if (!start_winsock()) { snprintf(last_error, sizeof last_error, "WSAStartup failed"); return -1; }
	sock_t s = socket(AF_INET, SOCK_DGRAM, 0);
	if (s == (sock_t)-1) { remember_error("socket"); return -1; }
	struct sockaddr_in local;
	memset(&local, 0, sizeof local);
	local.sin_family = AF_INET;
	local.sin_addr.s_addr = htonl(address);
	local.sin_port = htons((uint16_t)port);
	if (bind(s, (struct sockaddr *)&local, sizeof local) != 0) { remember_error("bind"); close_sock(s); return -1; }
	if (make_nonblocking(s) != 0) { remember_error("nonblocking"); close_sock(s); return -1; }
	ignore_refusals(s);
	return (int64_t)s;
}

// The port `s` is bound to, or -1.
int64_t pmr_udp_port(int64_t s) {
	struct sockaddr_in local;
	socklen_t length = sizeof local;
	if (getsockname((sock_t)s, (struct sockaddr *)&local, &length) != 0) { remember_error("getsockname"); return -1; }
	return ntohs(local.sin_port);
}

// Sends one datagram of n bytes: n on success, -1 on failure. A full send buffer drops the datagram, as a network would.
int64_t pmr_udp_send(int64_t s, uint32_t address, int64_t port, const uint8_t *data, int64_t n) {
	struct sockaddr_in peer;
	memset(&peer, 0, sizeof peer);
	peer.sin_family = AF_INET;
	peer.sin_addr.s_addr = htonl(address);
	peer.sin_port = htons((uint16_t)port);
	int64_t sent = sendto((sock_t)s, (const char *)data, (int)n, 0, (struct sockaddr *)&peer, sizeof peer);
	if (sent < 0) {
		if (would_block()) return 0;
		remember_error("sendto");
		return -1;
	}
	return sent;
}

// Takes the next datagram into buf: its length, and its sender through from_address and from_port; -2 when none has
// arrived; -1 on failure.
int64_t pmr_udp_receive(int64_t s, uint8_t *buf, int64_t capacity, uint32_t *from_address, int64_t *from_port) {
	struct sockaddr_in peer;
	socklen_t length = sizeof peer;
	int64_t got = recvfrom((sock_t)s, (char *)buf, (int)capacity, 0, (struct sockaddr *)&peer, &length);
	if (got < 0 && truncated()) got = capacity;
	if (got < 0) {
		if (would_block() || stale_refusal()) return -2;
		remember_error("recvfrom");
		return -1;
	}
	*from_address = ntohl(peer.sin_addr.s_addr);
	*from_port = ntohs(peer.sin_port);
	return got;
}

void pmr_udp_close(int64_t s) { close_sock((sock_t)s); }
