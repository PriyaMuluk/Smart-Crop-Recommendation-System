#include<stdio.h>
int main()
{
	int a[50][50],b[50][50],result[10][10]={0};
	int i,j,m1,m2,n1,n2,k;
	printf("enter rows ans col 1st matrix");
	scanf("%d%d",&m1,&n1);
	
		printf("enter rows ans col 2st matrix");
	scanf("%d%d",&m2,&n2);
	
	printf("enter 1 st matrix");
	for(i=0;i<m1;i++)
	{
		for(j=0;j<n1;j++)
		{
			scanf("%d",&a[i][j]);
		}
	}


	printf("enter 2st matrix");
	for(i=0;i<m2;i++)
	{
		for(j=0;j<n2;j++)
		{
			scanf("%d",&b[i][j]);
		}
	}
	
		for(i=0;i<m1;i++)
	{
		for(j=0;j<n2;j++)
		{
			for(k=0;k<n1;k++)
			{
				result[i][j]+=a[i][k]*b[k][j];
			}
		}
	}
	
		printf("multiplication of matrix");
	for(i=0;i<m1;i++)
	{
		for(j=0;j<n2;j++)
		{
			printf("%d\t\t",&result[i][j]);
		}
		printf("\n");
			}
}
