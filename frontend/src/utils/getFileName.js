const FILE_NAME_PATTERN = /filename\*?=(?:UTF-8'')?"?([^";]+)"?/i

export function getFileName(disposition) {
  const match = disposition?.match(FILE_NAME_PATTERN)
  return match ? decodeURIComponent(match[1]) : 'download'
}
