# IDA 远程调试速查（Windows IDA + WSL）

## 一、准备工作（每次开调前）

**1. WSL 里启动调试服务，窗口保持不关：**

```bash
~/linux_server
# 显示 Listening on ...:23946 即正常
```

（文件已拷好就不用再拷；没有的话：`cp "/mnt/g/Program Files/IDA Professional 9.4/dbgsrv/linux_server" ~/ && chmod +x ~/linux_server`）

**2. IDA 里选调试器：**

`Debugger → Select debugger → Remote Linux debugger`

**3. `Debugger → Process options` 填参数：**

| 栏位 | 填什么 |
|---|---|
| Application | **WSL 路径**的程序全名，如 `/mnt/g/ctf/.../4d795e...` |
| Input file | **留空**（填成目录会报 Input file is missing） |
| Directory | 程序所在目录（WSL 路径） |
| Hostname | `localhost`，不行换 WSL 的 IP（`hostname -I`） |
| Port | `23946` |
| Password | 留空 |

## 二、每次调试的标准动作

```
G → 输入 main 回车      跳到 main
F2                     在第一条指令下断点（行首变红）
F9                     启动，弹安全提示点 Yes
                       → 自动停在 main 断点
F8 / F7                开始单步
```

程序要输入时**去 WSL 窗口敲**；调完一轮在 `Debugger → Terminate process` 结束后可重新 F9。

## 三、快捷键表

| 键 | 作用 |
|---|---|
| **F9** | 启动 / 继续运行（“放开”），到下一个断点或结束 |
| **F8** | 下一步，不进函数（Step over） |
| **F7** | 下一步，进入函数（Step into） |
| **Ctrl+F7** | 运行到当前函数返回 |
| **F4** | 运行到光标所在行 |
| **F2** | 下断点 / 取消断点 |
| **Ctrl+F2** | 终止被调试程序 |
| **G** | 跳转到指定地址/函数名（静态分析也常用） |
| **F5** | 看伪代码（分析用） |

辅助窗口：`Debugger → Debugger windows` 里开 **Registers（寄存器）**、**Stack view（栈）**、**Modules（模块）**，单步时重点盯 `EIP`、`ESP` 和栈内容。

## 四、两个记住就少走弯路的点

1. **路径一律用 WSL 的 `/mnt/g/...`**，不能写 `G:\`；Hostname 空着 OK 就是灰的。
2. **带 payload 的调试别在 IDA 里手敲**（地址含不可打印字节），用 gdb 更快：

```bash
gdb -q ./程序名
(gdb) break main
(gdb) run < payload.bin     # 喂 payload
(gdb) info registers        # 看寄存器，崩了看 eip
(gdb) x/16xw $esp           # 看栈
(gdb) continue              # 等价 F9
```

一句话分工：**IDA 图形化单步用来看懂程序流程，gdb + payload 文件用来调 exploit**。