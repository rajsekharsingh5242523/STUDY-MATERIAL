#include <stdio.h>
#include <stdlib.h>
#include <cmath>

int main() {


    int x = -123;
    bool negative = x < 0;

    x =  abs(x);

    int answer = 0;
        while(x > 0){
            int holder = x % 10;
            if (answer > (pow(2,31))){
                return 0;
            }
            answer = answer * 10 + holder;
            x = x / 10;
        };

    if(negative){
        answer = -answer;
    }  

   
    
    printf("%d",answer);
}

