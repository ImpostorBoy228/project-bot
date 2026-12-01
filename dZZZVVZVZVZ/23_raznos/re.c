#include <stdio.h>

int f(int x, int y) {
    if (x==y) { return 1;}
    if (x>31 || x==6 || x==17) {return 0;}
    return f(x+2,y)+f(x*5,y)+f(x+3,y);
}

int main()
{
    printf("%d\n", f(1,31));
}
