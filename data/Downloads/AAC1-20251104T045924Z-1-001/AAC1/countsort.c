#include<stdio.h>
void countsort(int arr[],int n)
{
	int max,i,j=arr[0];
	
	
	for(i=1;i<n;i++)
	{
		if(arr[i]>max)
		{
			max=arr[i];
		}
	}
	int count[max+1];
	for(i=0;i<=max;i++)
	{
		count[i]=0;
		printf("%d\n",count[i]);
	}
	for(i=0;i<n;i++)
	{
	int r=count[arr[i]]++;
		printf("%d\n",r);
		
	}
	printf("sorted array");
	for(i=0;i<=max;i++)
	for(j=0;j<count[i];j++)
	printf("%d",i);
	
}
int main()
{
	int n,i;
	printf("enter the numbers");
	scanf("%d",&n);
	int arr[n];
	printf("enter numbers");
	for( i=0;i<n;i++)
	{
		scanf("%d",&arr[i]);
	}
	countsort(arr,n);
	return 0;
}
