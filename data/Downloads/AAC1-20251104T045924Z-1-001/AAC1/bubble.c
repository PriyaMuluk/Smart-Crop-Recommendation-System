#include<stdio.h>
void bubblesort(int arr[],int n)
{
	int i,j,temp;
	for(i=n;i>0;i--)
	{
		for( j=0;j<i-1;j++)
		{
			if(arr[j]>arr[j+1])
			{
				temp=arr[j];
				arr[j]=arr[j+1];
				arr[j+1]=temp;
			}
			
		}
	}
}
int main()
{
	int n,i,arr[10];
	printf("\n enter how many number");
	scanf("%d",&n);
	printf("enter the numbers");
	for(i=0;i<n;i++)
	{
		scanf("%d",&arr[i]);
	}
	bubblesort(arr,n);
	
	
	printf("sorted order by ascending order:\n");
	for(i=0;i<n;i++)
	{
		printf("%d\t",arr[i]);
	}
	return 0;
}
