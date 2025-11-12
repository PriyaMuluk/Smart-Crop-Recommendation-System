#include<stdio.h>

int printNatural(int n)
{
	if(n==0)
	return;
	printNatural(n-1);
	printf("%d",n);
	
}
int main()
{
	int num;
	printf("Enter the number");
	scanf("%d",&num);
	printf("Natural numberfrom 1 to n %d  \t\n",num);
	printNatural(num);
	return 0;
}
