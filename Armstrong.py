#include <stdio.h>
#include <math.h>

int main() {
    int num, temp, digit, sum = 0, n = 0;
    
    printf("Enter a number: ");
    scanf("%d", &num);
    
    temp = num;
    // Count digits
    while(temp != 0) {
        n++;
        temp /= 10;
    }
    
    temp = num;
    while(temp > 0) {
        digit = temp % 10;
        sum += pow(digit, n);
        temp /= 10;
    }
    
    if(num == sum)
        printf("%d is an Armstrong Number", num);
    else
        printf("%d is NOT an Armstrong Number", num);
    
    return 0;
}
