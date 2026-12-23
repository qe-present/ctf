# 启动

首先先运行一下程序

![](asset/readme.png)

使用ida加载exe文件。

从前面可以发现是有打印的，搜索一下打印

直接搜索password

![](asset/PixPin_2026-12-22_23-45-51.png)

可以发现是搜索得出来的

![](asset/PixPin_2026-12-22_23-46-29.png)

第一个是文本段，第二个是data段，因此，选择第一个，

f5看一下伪c代码，发现关键的代码

```
  sub_140001CB0(a1: std::cout, a2: "Enter password: ");
  sub_140001E90(a1: std::cin, a2: Buf2);
  v27 = Buf2;
  v28 = (void **)Buf2[0];
  v29 = v50;
  if ( v50 > 0xF )
    v27 = (void **)Buf2[0];
  v46 = _mm_srli_si128(v24, 8).m128i_u64[0];
  v30 = v47;
  if ( v46 > 0xF )
    v30 = (_QWORD *)v23.m128i_i64[0];
  if ( v24.m128i_i64[0] == v49 )
  {
    if ( v24.m128i_i64[0] != 0 )
    {
      v31 = memcmp(Buf1: v30, Buf2: v27, Size: v24.m128i_u64[0]) == 0;
      v29 = v50;
    }
    else
    {
      v31 = true;
    }
  }
```

sub_140001CB0看来是print函数

sub_140001E90是input函数，从键盘输入

密码是Buf2

往下面看，

```
      v31 = memcmp(Buf1: v30, Buf2: v27, Size: v24.m128i_u64[0]) == 0;
```

其中memcmp是一个c函数

https://www.runoob.com/cprogramming/c-function-memcmp.html

说白了，就是比较长度的，这个函数显然就很关键了

直接在这个函数调用之前打上断点，f2打上断点，在伪函数也打上断点

![](asset/PixPin_2026-12-22_23-54-04.png)

![](asset/PixPin_2026-12-23_00-09-11.png)

选择local windows debug

![](asset/PixPin_2026-12-22_23-55-06.png)



输入1，发现在伪函数断下来了

![](asset/PixPin_2026-12-23_00-10-10.png)



而在汇编窗口

![](asset/PixPin_2026-12-23_00-11-16.png)

发现是在movq    r8, xmm6     ，这个汇编语句中停下来

看一下堆栈

![](asset/PixPin_2026-12-23_00-12-56.png)

windows函数调用约定，第一个参数在rcx，第二个参数在rdx

可以发现目前rcx是0，rdx就是输入的字符串1

按f8下一步，如果一直按f8，可以发现根本没有call memcmp哪里停下来

就说明分支没有走到调用函数那一步，

那么

```
cmp     r8, [rbp+0A0h+var_118]
jz      short loc_7FF6A1511673
```

这两个指令比较关键了

cmp是计算两个操作数的差，并把比较结果记录到 CPU 标志位中，供后面的指令判断。

jz是判断当零标志位 ZF = 1 时跳转

两个汇编代码的意思是，r8的操作数和 [rbp+0A0h+var_118]地址的操作数是否相等，相等就跳转loc_7FF6A1511673

这一步比较关键的。

那么在cmp     r8, [rbp+0A0h+var_118]打上断点。

运行到指令之前，看看堆栈

![](asset/PixPin_2026-12-23_19-46-27.png)



r8是等于4的，[rbp+0A0h+var_118]地址里面存放的数好像看不出来。

zf现在是1，继续f8。

![](asset/PixPin_2026-12-23_19-49-45.png)



zf被设置成了0。

不会跳转，这里显然就有问题了，那么直接修改zf，设置为1。

鼠标右键zf，第一个选项，或者鼠标移动到zf上面，按e即可修改

![](asset/PixPin_2026-12-23_20-01-05.png)

修改完成之后，即可，跳转到call

![](asset/PixPin_2026-12-23_20-02-46.png)

rcx可以发现是2143

rdx可以发现是输入的1

那么可以确定密码可能是2143

![](asset/PixPin_2026-12-23_20-04-34.png)

ok！！！！！！！！！













