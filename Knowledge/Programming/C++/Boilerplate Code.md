```cpp
#include <iostream>
using namespace std;
int main(){
    ----- Process -----;
    return 0;
}
```

## How Code Works
![[Pasted image 20261014082453.png]]

## Pre-processor Directive
- Directive : a statements that tells instructions to compiler
- Pre-processor : Instructions to do before compilation
- for eg - cout, cin -> written in the `<iostream>` header file.
- header files includes pre written codes that's required to execute our program. 
- eg - iostream, vector
- **Macros** - symbolic constants
```cpp
#include <iostream>
#define PI 3.14;
int main(){
    cout<<PI<<endl; //3.14
    return 0;
}  
```


## Main function 
- It is the starting point of the execution of the program
- ![[Pasted image 20261014083922.png]]
- ![[Pasted image 20261014084104.png]]
- cout ki registry namespace mein registered hai
- cout defines in iostream but it declared in std