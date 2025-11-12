#include<stdio.h>
int main()
{
	int i, n,c=0;
	printf("enter the number");
	scanf("%d",&n);
	if(n<=1)
	{
		printf("%d not prime number",n);
	return 0;
}
	for( i=2;i<n;i++)
	{
		if(n%i==0)
	     {
	     	c=1;
	     	break;
		 }
}
if(c==0)

	printf("%d prime number",n);


else
	printf("not prime number%d\n",n);	

}
