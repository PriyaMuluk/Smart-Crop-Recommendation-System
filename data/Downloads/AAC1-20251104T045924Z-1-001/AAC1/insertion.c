#include<stdio.h>
#include<time.h>
int main()
{
	int arr[10],n,i;

	
	printf("enter number of elements");
	scanf("%d",&n);
printf("enter %d elements ",n);
for(i=0;i<n;i++)
{
	scanf("%d",&arr[i]);
}
	clock_t start=clock();
	insertionsort(arr,n);
		clock_t end=clock();
		printf("sorted array==");
	for(i=0;i<n;i++)
{
printf("%d",arr[i]);
}  
	 double time_taken=((double)(end-start))/CLOCKS_PER_SEC;
	 printf("Time:%f se",time_taken);
	return 0;
}
void insertionsort(int arr[],int n)
{
	int i,key,j;
	for(i=1;i<n;i++)
	{
		key=arr[i];
		j=i-1;
		
		while(j>=0 && arr[j]>key)
		{
			arr[j+1]=arr[j];
			j=j-1;
		}
		arr[j+1]=key;
	}
}
