#include<stdio.h>
int main()
{
	int a,b,c;
	printf("enter the 3 numbers");
	scanf("%d %d %d",&a,&b,&c);
	
	if(a>b)
	{
		if(a>c)
		printf("This is greatest number %d",a);
		else
		printf("this is greatest number %d",c);
	}
	else
	
	{
	
	if(b>c)
	{
		printf("this is greatest number %d\n",b);
	}
	else
	printf("this is greatest number %d\n",c);
}
	return 0;
}
