#include<stdio.h>
int main()
{
	int i,n,arr[100],key,found=0;
	printf("enter the elements");
	scanf("%d",&n);
	printf("enter the array");
	for(i=0;i<n;i++)
	{
	scanf("%d",&arr[i]);
    }
    printf("enter the key element");
    scanf("%d",&key);
    for(i=0;i<n;i++)
    {
    	if(arr[i]==key)
    	{
    		found=1;
    		break;
		}
	}
	if(found)
	{
		printf("element is found th position",i+1);
	}
	else
	printf("element is not found  position");
	
}
