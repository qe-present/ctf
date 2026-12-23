# 分析

ida按f5反编译失败，考虑手动反编译

从ida中复制，如果说有地址，可以考虑替换

```
^[ \t]*\.text:[0-9A-Fa-f]+[ \t]*
```

## main函数汇编代码

最终结果如下

```
 main            proc near               ; DATA XREF: _start+1D↑o

buf             = byte ptr -410h
var_4           = dword ptr -4

; __unwind {
push    rbp
mov     rbp, rsp
sub     rsp, 410h
mov     rax, cs:stdin@@GLIBC_2_2_5
mov     esi, 0          ; buf
mov     rdi, rax        ; stream
call    _setbuf
mov     rax, cs:stdout@@GLIBC_2_2_5
mov     esi, 0          ; buf
mov     rdi, rax        ; stream
call    _setbuf
mov     rax, cs:stderr@@GLIBC_2_2_5
mov     esi, 0          ; buf
mov     rdi, rax        ; stream
call    _setbuf
lea     rdi, s          ; "Show me your magic!"
call    _puts
lea     rax, [rbp+buf]
mov     edx, 400h       ; nbytes
mov     rsi, rax        ; buf
mov     edi, 0          ; fd
mov     eax, 0
call    _read
mov     [rbp+var_4], eax
cmp     [rbp+var_4], 0
jg      short loc_11D6
mov     eax, 0
jmp     short locret_11E4
; ---------------------------------------------------------------------------

loc_11D6:                               ; CODE XREF: main+78↑j
lea     rax, [rbp+buf]
call    rax
mov     eax, 0

locret_11E4:                            ; CODE XREF: main+7F↑j
leave
retn
; } // starts at 1155
main            endp
```



## 手动编译

### 第一段

```
buf             = byte ptr -410h
var_4           = dword ptr -4
```



声明两个变量，

buf = byte ptr -410h



```text
buf 位于 rbp-0x410
IDA 按 1 字节的内存单元看待它
```



可能的类型



```
char buf[...];
signed char buf[...];
unsigned char buf[...];
uint8_t buf[...];
```

-0x410 是位置，不是数组长度。因此，c里面可以确定是类似数组，

在汇编里面，buf 是栈上的连续字节缓冲区，总之是连续的，不一定是数组。



```
var_4           = dword ptr -4
```



var_4是一个变量名，字节数是4个字节，dword，double word ，表示两个字，4个字节

C里面的类型，可能是

```
int
unsigned int
int32_t
uint32_t
float
```

类型是无法确定的

### 第二段

```
push    rbp
mov     rbp, rsp
sub     rsp, 410h
```

这三句是 64 位函数常见的栈帧初始化代码，作用是：保存调用者的现场，并为 main 的局部变量分配栈空间。

`rsp`：栈顶指针，始终指向当前栈顶

`rbp`：栈帧基址指针，用来定位当前函数的局部变量、保存的现场等

```
push    rbp
```

push入栈，表示，保存旧的 `rbp`

```
mov     rbp, rsp
```

建立当前函数的栈帧

从这里开始，`rbp` 就作为 `main` 自己的栈帧基准。

之后访问局部变量，就可以写成

```
[rbp-4]
[rbp-0x410]
```

继续

```
sub     rsp, 410h
```

表示预留局部变量空间，也就是向低地址移动栈顶，为 `main` 预留 `0x410` 字节的栈空间。

### 第三段

```
mov     rax, cs:stdin@@GLIBC_2_2_5
mov     esi, 0          ; buf
mov     rdi, rax        ; stream
call    _setbuf
```

首先，

```
mov     rax, cs:stdin@@GLIBC_2_2_5
```

mov是移动的意思，这个代码可以理解为

```
rax=stdin
```

**stdin**，这是 glibc 提供的标准输入流，通常对应键盘输入

**@@GLIBC_2_2_5**，动态链接符号的版本信息

```
stdin             符号名称
@@                默认符号版本
GLIBC_2_2_5       该符号的 glibc 版本标签
```

总之，rax=stdin，最关键的一点。

接下来

```
mov     esi, 0  
```

考虑linux参数寄存器约定

```
rdi → rsi → rdx → rcx → r8 → r9
```

| 第几个参数 | 64 位寄存器 | 低 32 位写法 |
| ---------- | ----------- | ------------ |
| 第 1 个    | `rdi`       | `edi`        |
| 第 2 个    | `rsi`       | `esi`        |
| 第 3 个    | `rdx`       | `edx`        |
| 第 4 个    | `rcx`       | `ecx`        |
| 第 5 个    | `r8`        | `r8d`        |
| 第 6 个    | `r9`        | `r9d`        |

第二个参数设置为0

```
mov     rdi, rax  
```

rdi=rax=stdin，

第一个参数设置为stdin

```
call    _setbuf
```

调用_setbuf

第三段的整合c代码

```
setbuf(stdin,NULL)
```

不是null，因为 C 标准库定义了宏 `NULL`，但没有默认定义小写的 `null`





























