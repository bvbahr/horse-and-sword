// What bench/net/udp_check.pmr does to a socket of core/net/udp to see it fail: a socket never fails so on a loopback that
// is left alone.
#if !defined(_WIN32) && !defined(_POSIX_C_SOURCE)
#define _POSIX_C_SOURCE 200809L
#endif
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <winsock2.h>
#else
#include <errno.h>
#include <limits.h>
#include <netinet/in.h>
#include <poll.h>
#include <string.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>
#endif
#include <stdint.h>

#ifdef _WIN32
#ifndef SIO_UDP_CONNRESET
#define SIO_UDP_CONNRESET _WSAIOW(IOC_VENDOR, 12)
#endif
int64_t net_faults_report_refusals(int64_t s) {
	DWORD on = 1, returned = 0;
	return WSAIoctl((SOCKET)s, SIO_UDP_CONNRESET, &on, sizeof on, NULL, 0, &returned, NULL, NULL) == 0;
}
int64_t net_faults_next(int64_t s) {
	char byte;
	if (recvfrom((SOCKET)s, &byte, 1, 0, NULL, NULL) >= 0) return 0;
	int error = WSAGetLastError();
	return error == WSAEWOULDBLOCK ? 0 : error;
}
// Winsock's recvfrom already consumes WSAECONNRESET, so there is no separate error queue to drain.
void net_faults_clear_refusals(int64_t s) { (void)s; }
// Waits up to `timeout_ms` for a readable/error event on `s` without consuming the error: 1 ready, 0 timeout, -1 failed.
int64_t net_faults_wait_refusal(int64_t s, int64_t timeout_ms) {
	if (timeout_ms < 0) timeout_ms = 0;
	if (timeout_ms > 3600000) timeout_ms = 3600000;
	fd_set readfds;
	FD_ZERO(&readfds);
	FD_SET((SOCKET)s, &readfds);
	struct timeval tv;
	tv.tv_sec = (long)(timeout_ms / 1000);
	tv.tv_usec = (long)((timeout_ms % 1000) * 1000);
	int rc = select(0, &readfds, NULL, NULL, &tv);
	if (rc < 0) return -1;
	return rc > 0 && FD_ISSET((SOCKET)s, &readfds) ? 1 : 0;
}
void net_faults_close(int64_t s) { closesocket((SOCKET)s); }
#else
static int64_t monotonic_ms(void) {
	struct timespec ts;
	if (clock_gettime(CLOCK_MONOTONIC, &ts) != 0) return -1;
	return (int64_t)ts.tv_sec * 1000 + (int64_t)(ts.tv_nsec / 1000000);
}
// Has the system report on a receive of `s` that an earlier send from it found nobody listening: 1, or 0 if it will not.
int64_t net_faults_report_refusals(int64_t s) {
	int on = 1;
	return setsockopt((int)s, IPPROTO_IP, IP_RECVERR, &on, sizeof on) == 0;
}
// The system's number for the failure the next receive of `s` meets, or 0 when it meets none.
int64_t net_faults_next(int64_t s) {
	char byte;
	if (recv((int)s, &byte, 1, 0) >= 0) return 0;
	return errno == EAGAIN || errno == EWOULDBLOCK ? 0 : errno;
}
// Drains stale MSG_ERRQUEUE entries before the next probe: under Linux IP_RECVERR, regular recvmsg(..., 0) clears sk_err
// without popping sk_error_queue, so draining first ensures poll() only wakes on a fresh refusal pending for udp::receive.
void net_faults_clear_refusals(int64_t s) {
#ifdef MSG_ERRQUEUE
	char byte;
	struct iovec into = { .iov_base = &byte, .iov_len = sizeof byte };
	struct msghdr message;
	for (;;) {
		memset(&message, 0, sizeof message);
		message.msg_iov = &into;
		message.msg_iovlen = 1;
		ssize_t got = recvmsg((int)s, &message, MSG_ERRQUEUE | MSG_DONTWAIT);
		if (got >= 0 || errno == EINTR) continue;
		break;
	}
#else
	(void)s;
#endif
}
// Waits up to `timeout_ms` for an error to become pending on `s` without consuming it: 1 ready, 0 timeout, -1 failed.
int64_t net_faults_wait_refusal(int64_t s, int64_t timeout_ms) {
	if (timeout_ms < 0) timeout_ms = 0;
	if (timeout_ms > 3600000) timeout_ms = 3600000;
	int64_t start_ms = monotonic_ms();
	if (start_ms < 0) return -1;
	int64_t deadline_ms = start_ms + timeout_ms;
	int64_t now_ms = start_ms;
	for (;;) {
		int64_t remaining = deadline_ms - now_ms;
		int wait_ms = remaining <= 0 ? 0 : remaining > INT_MAX ? INT_MAX : (int)remaining;
		struct pollfd pfd;
		pfd.fd = (int)s;
		pfd.events = 0;
		pfd.revents = 0;
		int rc = poll(&pfd, 1, wait_ms);
		if (rc > 0) return (pfd.revents & POLLERR) != 0 ? 1 : -1;
		if (rc == 0) return 0;
		if (errno != EINTR) return -1;
		now_ms = monotonic_ms();
		if (now_ms < 0) return -1;
		if (now_ms >= deadline_ms) return 0;
	}
}
// Closes `s` beneath whoever holds it.
void net_faults_close(int64_t s) { close((int)s); }
#endif
