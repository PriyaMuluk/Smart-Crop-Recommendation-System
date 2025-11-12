#include<stdio.h>

int main()
{
	int n,k,sum=0;
	printf("enter the positive integer");
	scanf("%d",&n);
	for(k=1;k<n;k++)
	{
		if(n%k==0)
		{
			sum=sum+k;
		}
	}
	if(sum==n)
	{
		printf("perfect number");
	}
	else
	{
		printf("not perfect number");
	}
}
