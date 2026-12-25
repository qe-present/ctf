text = input("请输入英文：")

# 英文使用 UTF-8 编码，与 ASCII 编码结果相同
hex_data = text.encode("utf-8").hex().upper()

print("十六进制（带空格）：", " ".join(hex_data[i:i + 2] for i in range(0, len(hex_data), 2)))
print("十六进制（不带空格）：", hex_data)