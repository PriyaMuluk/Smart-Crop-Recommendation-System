#include<stdio.h>
int isPrime(int n)
{
	int i;
	if(n<=1)
	return 0;
	for( i=2;i<=n/2;i++)
	{
		if(n%i==0)
		 return 0;
	}
		return 1;
	
	
}
int main()
{
	int num;
	printf("enter the number");
	scanf("%d",&num);
	if(isPrime(num))
	printf("prime number %d\n",num);
	else
	printf("not prime %d\n",num);
	return 0;
}
