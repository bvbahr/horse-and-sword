// UDP datagrams and the lookup of a host's name for core/net/udp.pmr: pomar's std/net has TCP only, so this is the one
// place the OS socket API is touched. A socket is an int64_t (an fd, or a SOCKET on Windows) that never blocks.
// Addresses are IPv4, as a host order integer. Failures are negative and pmr_udp_error says why, on the calling thread.
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <winsock2.h>
#include <ws2tcpip.h>
#else
#define _GNU_SOURCE
#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <netdb.h>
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
static int port_taken(void) { return WSAGetLastError() == WSAEADDRINUSE; }
// The system keeps the port in reserve, or another program holds it for itself alone.
static int port_denied(void) { return WSAGetLastError() == WSAEACCES; }
static int address_not_here(void) { return WSAGetLastError() == WSAEADDRNOTAVAIL; }
static int none_waiting(void) { return WSAGetLastError() == WSAEWOULDBLOCK; }
static int no_room(void) { return WSAGetLastError() == WSAEWOULDBLOCK || WSAGetLastError() == WSAENOBUFS; }
static int socket_broken(void) {
	switch (WSAGetLastError()) {
	case WSANOTINITIALISED: case WSAEBADF: case WSAENOTSOCK: case WSAEFAULT: case WSAEOPNOTSUPP:
	case WSAENOTCONN: case WSAESHUTDOWN: case WSAEDESTADDRREQ:
		return 1;
	default:
		return 0;
	}
}
static int make_nonblocking(sock_t s) {
	u_long on = 1;
	return ioctlsocket(s, FIONBIO, &on);
}
static void close_sock(sock_t s) { closesocket(s); }
// The next datagram into buf: its length, or -1 on failure. `cut` says it was longer than buf, which Winsock reports
// as a failure.
static int64_t take(sock_t s, uint8_t *buf, int64_t capacity, struct sockaddr_in *peer, int *cut) {
	int length = sizeof *peer;
	int got = recvfrom(s, (char *)buf, (int)capacity, 0, (struct sockaddr *)peer, &length);
	*cut = got < 0 && WSAGetLastError() == WSAEMSGSIZE;
	return got;
}
#ifndef SIO_UDP_CONNRESET
#define SIO_UDP_CONNRESET _WSAIOW(IOC_VENDOR, 12)
#endif
// Winsock reports on a later receive that an earlier send found nobody listening, one failure for each such send. This
// stops it; a system that ignores it, and what else Winsock reports so, is for the receive's caller to get past.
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
// What getaddrinfo's failure was. Winsock's headers give EAI_NODATA the value of EAI_NONAME, so its own codes tell
// a name with no address of the family asked for from no name.
static int no_such_name(int code) { return code == WSAHOST_NOT_FOUND; }
static int no_address(int code) { return code == WSANO_DATA; }
static const char *lookup_words(int code) { return gai_strerrorA(code); }
#else
typedef int sock_t;
static void remember_error(const char *op) { snprintf(last_error, sizeof last_error, "%s: %s", op, strerror(errno)); }
static int port_taken(void) { return errno == EADDRINUSE; }
// A low port is denied to a program without the system's leave.
static int port_denied(void) { return errno == EACCES; }
static int address_not_here(void) { return errno == EADDRNOTAVAIL; }
static int none_waiting(void) { return errno == EAGAIN || errno == EWOULDBLOCK; }
static int no_room(void) { return errno == EAGAIN || errno == EWOULDBLOCK || errno == ENOBUFS || errno == ENOMEM; }
static int socket_broken(void) {
	switch (errno) {
	case EBADF: case ENOTSOCK: case EFAULT: case EOPNOTSUPP: case ENOTCONN: case EPIPE: case EDESTADDRREQ:
		return 1;
	default:
		return 0;
	}
}
static int make_nonblocking(sock_t s) {
	int flags = fcntl(s, F_GETFL, 0);
	return flags < 0 ? -1 : fcntl(s, F_SETFL, flags | O_NONBLOCK);
}
static void close_sock(sock_t s) { close(s); }
// The next datagram into buf: its length, or -1 on failure. `cut` says it was longer than buf, which BSD sockets say
// only in the message's flags.
static int64_t take(sock_t s, uint8_t *buf, int64_t capacity, struct sockaddr_in *peer, int *cut) {
	struct iovec into = { .iov_base = buf, .iov_len = (size_t)capacity };
	struct msghdr message = { .msg_name = peer, .msg_namelen = sizeof *peer, .msg_iov = &into, .msg_iovlen = 1 };
	ssize_t got = recvmsg(s, &message, 0);
	*cut = got >= 0 && (message.msg_flags & MSG_TRUNC) != 0;
	return got;
}
// BSD sockets report no refusals of earlier sends on a socket that is not connected.
static void ignore_refusals(sock_t s) { (void)s; }
static int start_winsock(void) { return 1; }
// What getaddrinfo's failure was.
static int no_such_name(int code) { return code == EAI_NONAME; }
static int no_address(int code) { return code == EAI_NODATA || code == EAI_ADDRFAMILY; }
static const char *lookup_words(int code) { return code == EAI_SYSTEM ? strerror(errno) : gai_strerror(code); }
#endif

const char *pmr_udp_error(void) { return last_error; }

// The first IPv4 address the system's lookup has for `name`, through `address`: 0, -1 when there is no such name, -2
// when the name has no IPv4 address, -3 when the lookup itself failed.
int64_t pmr_udp_lookup(const uint8_t *name, uint32_t *address) {
	if (!start_winsock()) { snprintf(last_error, sizeof last_error, "WSAStartup failed"); return -3; }
	struct addrinfo wanted, *found = NULL;
	memset(&wanted, 0, sizeof wanted);
	wanted.ai_family = AF_INET;
	wanted.ai_socktype = SOCK_DGRAM;
	int code = getaddrinfo((const char *)name, NULL, &wanted, &found);
	if (code != 0) {
		if (no_such_name(code)) return -1;
		if (no_address(code)) return -2;
		snprintf(last_error, sizeof last_error, "%s", lookup_words(code));
		return -3;
	}
	*address = ntohl(((const struct sockaddr_in *)found->ai_addr)->sin_addr.s_addr);
	freeaddrinfo(found);
	return 0;
}

// A socket bound to `address`:`port` (port 0: the OS picks one). Otherwise -2 when another program has the port, -3 when the
// address is none of this machine's, -4 when the system denies the port, and -1 for any other failure.
int64_t pmr_udp_open(uint32_t address, int64_t port) {
	if (!start_winsock()) { snprintf(last_error, sizeof last_error, "WSAStartup failed"); return -1; }
	sock_t s = socket(AF_INET, SOCK_DGRAM, 0);
	if (s == (sock_t)-1) { remember_error("socket"); return -1; }
	struct sockaddr_in local;
	memset(&local, 0, sizeof local);
	local.sin_family = AF_INET;
	local.sin_addr.s_addr = htonl(address);
	local.sin_port = htons((uint16_t)port);
	if (bind(s, (struct sockaddr *)&local, sizeof local) != 0) {
		int64_t failed = port_taken() ? -2 : address_not_here() ? -3 : port_denied() ? -4 : -1;
		remember_error("bind");
		close_sock(s);
		return failed;
	}
	if (make_nonblocking(s) != 0) { remember_error("nonblocking"); close_sock(s); return -1; }
	ignore_refusals(s);
	return (int64_t)s;
}

// The address this machine speaks to `remote_address` from, through `local_address`: 0, or -1 when it has no way there.
// A datagram socket that is connected only chooses its route, sending nothing, and is then asked for its own name.
// Windows' headers define `far` and `near` away, so no name here may be either.
int64_t pmr_udp_route_from(uint32_t remote_address, uint32_t *local_address) {
	if (!start_winsock()) return -1;
	sock_t s = socket(AF_INET, SOCK_DGRAM, 0);
	if (s == (sock_t)-1) return -1;
	struct sockaddr_in end;
	memset(&end, 0, sizeof end);
	end.sin_family = AF_INET;
	end.sin_addr.s_addr = htonl(remote_address);
	end.sin_port = htons(9);
	socklen_t length = sizeof end;
	int64_t found = -1;
	if (connect(s, (struct sockaddr *)&end, sizeof end) == 0 && getsockname(s, (struct sockaddr *)&end, &length) == 0) {
		*local_address = ntohl(end.sin_addr.s_addr);
		found = 0;
	}
	close_sock(s);
	return found;
}

// The port `s` is bound to, or -1.
int64_t pmr_udp_port(int64_t s) {
	struct sockaddr_in local;
	socklen_t length = sizeof local;
	if (getsockname((sock_t)s, (struct sockaddr *)&local, &length) != 0) { remember_error("getsockname"); return -1; }
	return ntohs(local.sin_port);
}

// Sends one datagram of n bytes: n on success, -1 when the socket itself has failed, -2 when this address could not be
// sent to, -3 when the system has no room for it now, which says nothing of the address.
// An error not known to be the socket's is taken to be the address's: ending a host over one player's address costs
// everyone the battle, while a socket that is truly dead fails its next receive too.
int64_t pmr_udp_send(int64_t s, uint32_t address, int64_t port, const uint8_t *data, int64_t n) {
	struct sockaddr_in peer;
	memset(&peer, 0, sizeof peer);
	peer.sin_family = AF_INET;
	peer.sin_addr.s_addr = htonl(address);
	peer.sin_port = htons((uint16_t)port);
	int64_t sent = sendto((sock_t)s, (const char *)data, (int)n, 0, (struct sockaddr *)&peer, sizeof peer);
	if (sent < 0) {
		int broken = socket_broken(), full = no_room();
		remember_error("sendto");
		return broken ? -1 : full ? -3 : -2;
	}
	return sent;
}

// Takes the next datagram into buf: its length, and its sender through from_address and from_port. Otherwise -1 when the
// socket itself has failed, -2 when none has arrived, -3 when the receive failed for a reason not known to be the
// socket's, such as what became of an earlier send, and -4 when the datagram was longer than buf and is dropped, since
// what is left of it could pass for a whole one. After -3 and -4 others may be waiting.
int64_t pmr_udp_receive(int64_t s, uint8_t *buf, int64_t capacity, uint32_t *from_address, int64_t *from_port) {
	struct sockaddr_in peer;
	int cut;
	int64_t got = take((sock_t)s, buf, capacity, &peer, &cut);
	if (cut) return -4;
	if (got < 0) {
		if (none_waiting()) return -2;
		int broken = socket_broken();
		remember_error("receive");
		return broken ? -1 : -3;
	}
	*from_address = ntohl(peer.sin_addr.s_addr);
	*from_port = ntohs(peer.sin_port);
	return got;
}

void pmr_udp_close(int64_t s) { close_sock((sock_t)s); }
