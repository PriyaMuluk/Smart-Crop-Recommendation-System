#include<stdio.h>
int main()
{
	int i,j,rows,col,diagonal1=0,diagonal2=0,m,n,k=0,
	sum_rows=0,sum_col=0,flag=0;
	
	printf("\nenter the rows");
	scanf("%d",&rows);
	col=rows;
	
	int a[rows][col];
	if(rows%2!=0)
	{
		m=0;n=rows-1;
		
		printf("\n enter magic square");
		for(i=0;i<rows;i++)
		{
			for(j=0;j<col;j++)
			{
				scanf("%d",&a[i][j]);
			}
		}
		printf("the given matrix \n");
		for(i=0;i<rows;i++)
		{
			for(j=0;j<col;j++)
			{
			printf("%d\t",a[i][j]);
			}
			printf("\n");
		}
		
		
		//sum of dia
		
		for(i=0;i<rows;i++)
	}
}
