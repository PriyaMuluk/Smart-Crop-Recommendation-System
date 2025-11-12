#include<stdio.h>
void main()
{
	int i,n;
	printf("enter the number");
	scanf("%d",&n);
	for(i=10;i>1;i--)
	{
		printf("%d=%d\n",i,n*i);
	}
}
