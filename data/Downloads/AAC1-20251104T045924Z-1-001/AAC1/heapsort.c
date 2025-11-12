#include<stdio.h>
#include<time.h>
void heapify(int arr[],int n,int i)
{
	int largest=i;
	int left=2*i+1;
	int right=2*i+2;
	
	if(left<n && arr[left]>arr[largest])
	{
		largest=left;
	}
	if(right<n && arr[right]>arr[largest])
	{
		largest=right;
	}
	if(largest!=i)
	{
		int temp=arr[i];
		arr[i]=arr[largest];
		arr[largest]=temp;
		
		heapify(arr,n,largest);
	}
}
void heapsort(int arr[],int n)
{
	int i;
	for(i=n/2-1;i>=0;i--)
	heapify(arr,n,i);
	
	for(i=n-1;i>0;i--)
	{
		int temp=arr[0];
		arr[0]=arr[i];
		arr[i]=temp;
		
		heapify(arr,i,0);
	}
}
int main()
{int i,n;
	printf("enter the numbers");
	scanf("%d",&n);
	
	int arr[n];
	
	printf("enter the array");
	for(i=0;i<n;i++)
	{
		scanf("%d",&arr[i]);
	}
	clock_t start=clock();
	heapsort(arr,n);
	clock_t end=clock();
	printf("sorted array");
	for(i=0;i<n;i++)
    {
    	printf("%d\n",arr[i]);
	}
	 double time_taken=((double)(end-start))/CLOCKS_PER_SEC;
	 printf("Time:%f se",time_taken);
}
