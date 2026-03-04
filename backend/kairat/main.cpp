#include <iostream>
using namespace std;

int main(int argc, char *argv[])
{
    int salamat = 1;
    int* sako = &salamat;

    cout << sako;
    cout << *sako << endl;
}