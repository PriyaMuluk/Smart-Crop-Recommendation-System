#include<stdio.h>
int main()
{
	int i,x,n;
	long result=1;
	printf("enter the base(x)");
	scanf("%d",&x);
	printf("enter the exponents(x)");
	scanf("%d",&n);
	
	if(n<0)
	printf("this is not support ");
else
  for(i=1;i<=n;i++)
  {
  	result=result*x;
  }
  printf("power %d\n %d\n %d\n",n,x,result);
  return 0;
}
