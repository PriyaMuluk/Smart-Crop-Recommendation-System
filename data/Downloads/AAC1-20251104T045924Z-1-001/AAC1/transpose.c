#include<stdio.h>
int main()
{
	int a[10][10],b[10][10],i,m,n,j;
	printf("enter rows");
	scanf("%d",&m);
	
		printf("enter cols");
	scanf("%d",&n);
	
printf("enter matrix");
for(i=0;i<m;i++)
{
	for(j=0;j<n;j++)
	{
		scanf("%d",&a[i][j]);
	}
}
for(i=0;i<m;i++)
{
	for(j=0;j<n;j++)
	{
		b[j][i]=a[i][j];
	}
}
printf("\n transpose matrix \n");
for(i=0;i<n;i++)
{
	for(j=0;j<m;j++)
	{
		printf("%d\t",b[i][j]);
	}
	printf("\n");
}
}
