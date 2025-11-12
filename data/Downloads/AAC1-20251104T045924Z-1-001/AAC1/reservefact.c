#include<stdio.h>
int fact(int n)
{
	if(n==0||n==1)
	{
		return 1;
	}
	else
	{
		return n*fact(n-1);
	}
}
int main()
{
	int num;
	printf("enter the number");
	scanf("%d",&num);
	if(num<0)
	{
		printf("fact is not defined");
	}
	else
	{
	
	printf("fact number%d is %d\n",num,fact(num));
}
	return 0;
	
}
