[题目](https://crackmes.one/crackme/6a36d8a4a4b247348ae80623)
```c
 v5 = 0;
      qmemcpy(v7, "CR4CKM3_1234", 12);
      while ( *((_BYTE *)v7 + v5) == ((unsigned __int8)((v4[v5] ^ 0x55) + 7) ^ 0x33) )
      {
        if ( ++v5 == 12 )
        {
          sub_7FF689AE1480(a1: "correct! You cracked it.\n");
          return 0;
        }
      }

```
1