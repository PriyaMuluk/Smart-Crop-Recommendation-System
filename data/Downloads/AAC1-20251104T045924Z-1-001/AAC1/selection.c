#include<stdio.h>
int main()
{
	int i,n,arr[100],min_idx,temp,j;
	printf("enter the elements");
	scanf("%d",&n);
	printf("enter the array");
	for(i=0;i<n;i++)
	{
	scanf("%d",&arr[i]);
    }
    for(i=0;i<n-1;i++)
    {
    	min_idx=i;
    	for(j=i+1;j<n;j++)
    	{
    		if(arr[j]<arr[min_idx])
    		{
    			min_idx=j;
			}
		}
		temp=arr[min_idx];
		arr[min_idx]=arr[i];
		arr[i]=temp;
		
	}
	printf("sorted order by ascending order:\n");
	for(i=0;i<n;i++)
	{
		printf("%d",arr[i]);
	}
	return 0;
}
