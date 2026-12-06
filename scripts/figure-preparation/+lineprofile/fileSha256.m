function digest = fileSha256(path)
%FILESHA256 Lower-case hex SHA-256 of a file.
%   Delegates to triofig.fileSha256, which reads through a DigestInputStream.
%   The earlier version passed a MATLAB int8 buffer to FileInputStream.read;
%   Java filled a copy of that buffer, so the digest covered only zeros and
%   depended on the file length alone.
digest = triofig.fileSha256(char(path));
end
