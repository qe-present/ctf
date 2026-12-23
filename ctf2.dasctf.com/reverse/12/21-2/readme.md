```
int __fastcall main(int argc, const char **argv, const char **envp)
{
  int stat_loc; // [rsp+4h] [rbp-3Ch] BYREF
  int i; // [rsp+8h] [rbp-38h]
  __pid_t pid; // [rsp+Ch] [rbp-34h]
  char s2[24]; // [rsp+10h] [rbp-30h] BYREF
  unsigned __int64 v8; // [rsp+28h] [rbp-18h]

  v8 = __readfsqword(0x28u);
  pid = fork();
  if ( pid != 0 )
  {
    waitpid(pid, &stat_loc, options: 0);
  }
  else
  {
    for ( i = 0; i <= strlen(s: flag); ++i )
    {
      if ( flag[i] == 105 || flag[i] == 114 )
        flag[i] = 49;
    }
  }
  printf(format: "input the flag:");
  __isoc99_scanf(a1: "%20s", s2);
  if ( strcmp(s1: flag, s2) == 0 )
    return puts(s: "this is the right flag!");
  else
    return puts(s: "wrong flag!");
}
```

