#include<stdio.h>
int main()
{
	int a[50][50],b[50][50],c[50][50],i,j,m,n;
	printf("enter rows");
	scanf("%d",&m);
	
	printf("enter cols");
	scanf("%d",&n);
	
	printf("enter first matrix");
	for(i=0;i<m;i++)
	{
		for(j=0;j<n;j++)
		{
			printf("enter %d row and %d col=",i,j);
			scanf("%d",&a[i][j]);
		}
	}
	printf("enter second matrix");
	for(i=0;i<m;i++)
	{
		for(j=0;j<n;j++)
		{
			printf("enter %d row and %d col=",i,j);
			scanf("%d",&b[i][j]);	
		}
	}
	printf("addition");
	for(i=0;i<m;i++)
	{
		for(j=0;j<n;j++)
		{
			c[i][j]=a[i][j]+b[i][j];
			
			printf("%d\t",c[i][j]);
			
		}
		printf("\n");
	}
	return 0;
}
