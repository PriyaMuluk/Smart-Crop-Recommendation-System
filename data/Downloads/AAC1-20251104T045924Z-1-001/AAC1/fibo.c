#include<stdio.h>
void main()
{
	int range,i,a=0,b=1,c;
	printf("enter the range");
	scanf("%d",&range);
	for(i=0;i<range;i++)
	{
		c=a+b;
		a=b;
		b=c;
	}
	printf(" fibo %d",c);
}
