#include <stdio.h>
#include <stddef.h>

typedef struct {
    int k;
    int v;
} unit;

unit cache[5000];
size_t csize = 0;

void cache_miss(int k, int v)
{
    cache[csize++] = (unit){k, v};
}

int cache_search(int k);

int f(int n) 
{
    if (n==1) {return 1;} 
    if (n==2) {return 2;} 
    return n*(n-1)+cache_search(n-1)+cache_search(n-2);
}

int cache_search(int k)
{
    for (int u = 0; u<csize; ++u) {
        if (cache[u].k==k) {
            return cache[u].v;
        }
    }

    int v = f(k);
    cache_miss(k, v);
    return v;
}


int main() {
    printf("%d\n", cache_search(2024)-cache_search(2022)-2*cache_search(2021)-cache_search(2020));
}
