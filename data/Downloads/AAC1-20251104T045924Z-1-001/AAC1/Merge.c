#include<stdio.h>
#include<stdlib.h>

void merge(int a[],int low,int mid,int high)
{
int i=low;
int j=mid+1;
int k=0;
int temp[100];

while(i<=mid && j<=high)
{
	if(a[i]<a[j])
	  temp[k++]=a[i++];
	  else
	  temp[k++]=a[j++];
	}	
	while(i<=mid)
	temp[k++]=a[i++];
	while(j<=high)
	temp[k++]=a[j++];
	for(i=low,k=0;i<=high;i++,k++)
	a[i]=temp[k];
	
}
void mergeSort(int a[],int low,int high)
{
	if(low<high)
	{
		int mid=(low+high)/2;
		
		mergeSort(a,low,mid);
		mergeSort(a,mid+1,high);
		merge(a,low,mid,high);
		
	}
}
int main()
{
	int n,a[50],i;
	printf("enter number of elements");
	scanf("%d",&n);
	printf("enter %d elements",n);
	for(i=0;i<n;i++)
	scanf("%d",&a[i]);
	
	mergeSort(a,0,n-1);
	printf("sorted aaray");
	for(i=0;i<n;i++)
	printf("--->%d",a[i]);
}
