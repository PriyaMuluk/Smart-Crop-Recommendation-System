#include<stdio.h>
int seq(int a[],int s,int key,int index)
{
	if(index>=s)
	return -1;
	if(a[index]==key)
	return index;
	
	return seq(a,s,key,index+1);
}
int main()
{
	int a[100],n,key,i,result;
	printf("enter limit");
	scanf("%d",&n);
	printf("enter numbers");
	for(i=0;i<n;i++)
	scanf("%d",&a[i]);
	printf("enter numbers to search");
	scanf("%d",&key);
	
	result=seq(a,n,key,0);
	if(result!=-1)
	printf("element %d found at index %d position %d\n",key,result,result+1);
	else
		printf("element %d not found at index %d position",key);
}

