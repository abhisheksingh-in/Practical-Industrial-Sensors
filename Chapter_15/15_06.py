import struct
words = (0x4148, 0x0000)
for pair in [words, words[::-1]]:
    data = struct.pack(">HH", *pair)
    value, = struct.unpack(">f", data)
    print(data.hex(), f"{value:.5g}")
