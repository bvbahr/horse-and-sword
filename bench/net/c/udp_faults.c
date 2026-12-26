// What bench/net/udp_check.pmr does to a socket of core/net/udp to see it fail: a socket never fails so on a loopback that
// is left alone.
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <winsock2.h>
#else
#include <errno.h>
#include <netinet/in.h>
#include <sys/socket.h>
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
void net_faults_close(int64_t s) { closesocket((SOCKET)s); }
#else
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
// Closes `s` beneath whoever holds it.
void net_faults_close(int64_t s) { close((int)s); }
#endif
