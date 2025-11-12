#include<stdio.h>
void Hanoi(int n,char A,char B,char C)
{
	if(n==1)
	{
		int temp=A;
		//A=B;
		B=temp;
		printf("move A to B");
		
	}
	else
	{
		
	}
	printf("move  ")
	return;
	hanoi(n-1,A,B,C	);
	printf("move disk %d from %c to %c\n");
	
}
int main()
{
	int n,i;
	printf("enter the num");
}
