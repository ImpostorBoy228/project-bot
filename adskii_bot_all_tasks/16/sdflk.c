#include <stdio.h>

int g(int n) {
    if (n>=30000) {return 3;}
    return g(n+3)+7;
}
int f(int n) {
    return g(n+1);
}

int main() {
    printf("%d", f(1500));
}
