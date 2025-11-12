#include<stdio.h>
int main()
{
	int arr[100],n,i,max;
	printf("enter the number");
	scanf("%d",&n);
	printf("enter the array");
	for(i=0;i<n;i++)
	{
		scanf("%d",&arr[i]);
	}
	max=arr[0];
	for(i=0;i<n;i++)
	{
		if(arr[i]>max)
		{
		 max=arr[i];
		}
	}
		printf("Maximum number %d\n",max);
}
