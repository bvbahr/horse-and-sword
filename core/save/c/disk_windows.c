// The lasting rename for core/save/disk_windows.pmr.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdint.h>

#define PATH_MOST 4096

// `length` bytes of UTF-8 as a wide string ended by a nul; 0 when they do not fit.
static int widen(const uint8_t *path, int64_t length, wchar_t *wide) {
	if (length <= 0 || length >= PATH_MOST) return 0;
	int made = MultiByteToWideChar(CP_UTF8, 0, (const char *)path, (int)length, wide, PATH_MOST - 1);
	wide[made] = 0;
	return made > 0;
}

// Renames `from` over `destination` and returns once the change is on the disk; 0 when it cannot.
int64_t pmr_disk_rename(const uint8_t *from, int64_t from_length, const uint8_t *destination, int64_t destination_length) {
	wchar_t wide_from[PATH_MOST];
	wchar_t wide_destination[PATH_MOST];
	if (!widen(from, from_length, wide_from) || !widen(destination, destination_length, wide_destination)) return 0;
	return MoveFileExW(wide_from, wide_destination, MOVEFILE_REPLACE_EXISTING | MOVEFILE_WRITE_THROUGH) ? 1 : 0;
}
