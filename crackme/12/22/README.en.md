# ezcrackme — Reversing Walkthrough

## Overview

`ezcrackme.exe` is a simple Windows crackme that prompts for a password and checks it against the correct one.

## Steps

1. Run the program — it prints `Enter password:`.

   ![](asset/readme.png)

2. Load the exe in IDA and search for the string `password`. It appears in the `.text` (code) segment, so pick that reference.

3. Decompile with F5. The key logic reads the input into `Buf2` and calls `memcmp` to compare it against the expected password:

   ```c
   sub_140001CB0(a1, "Enter password:");   // print
   sub_140001E90(a1, Buf2);                // read input from keyboard
   ...
   v31 = memcmp(v30, v27, size) == 0;      // key comparison
   ```

4. Set a breakpoint just before the `memcmp` call and debug with **Local Windows Debugger**. The relevant assembly is:

   ```asm
   cmp     r8, [rbp+var_118]
   jz      short loc_7FF6A1511673
   ```

   `cmp` computes the difference and sets the CPU flags; `jz` jumps only when the zero flag `ZF = 1` (equal).

5. Stepping through, `r8` holds `4`, but after `cmp` the `ZF` flag is cleared to `0`, so the branch to the `memcmp` call is **not** taken.

6. Force `ZF = 1` (right-click the flag → set to 1, or press `e` with the mouse over it) so execution reaches the `memcmp` call.

7. At the `memcmp` call, `rcx` = `2143` and `rdx` = the input we typed (`1`).

## Result

The correct password is **2143**.
