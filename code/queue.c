/* Chapter 1. The first shortest queue, from left to right.
   Compile with a C99 or later compiler. Try <= in place of <. */
#include <stdio.h>

int main(void)
{
    int ahead[] = {4, 2, 2};
    int best = 0;
    for (int i = 1; i < 3; ++i) {
        if (ahead[i] < ahead[best]) {
            best = i;
        }
    }
    printf("%c\n", "ABC"[best]);
    return 0;
}
