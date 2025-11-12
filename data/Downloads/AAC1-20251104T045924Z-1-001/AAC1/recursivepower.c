#include<stdio.h>
int pow(int x,int n)
{
	if(n==1)
	return x;
	else
	return x*pow(x,n-1);
}
int main()
{
	int n1,n2,y;
	printf("enter n1 and n2");
	scanf("%d%d",&n1,&n2);
	y=pow(n1,n2);
	printf("%d",y);
	return 0;
}
