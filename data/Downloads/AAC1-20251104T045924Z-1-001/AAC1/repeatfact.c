#include<stdio.h>
int main()
{
	unsigned long long fact=1;
	int i=1,n;
	printf("enter a number");
	scanf("%d",&n);
	do
	{
	fact=fact*i;
	i++;	
	}
	while(i<=n);
	printf("factorial number %d is %llu\n",n,fact);
	return 0;
}
