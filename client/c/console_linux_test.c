// What client/console_linux_test.pmr asks of the pipe that it reads a client's console from.
#define _GNU_SOURCE   // for a pipe's size
#include <fcntl.h>
#include <stdint.h>

// The bytes that the pipe of `end` takes, or -1. A new pipe takes less once its user has many of them open.
int64_t pmr_client_test_pipe_takes(int64_t end) { return fcntl((int)end, F_GETPIPE_SZ); }
