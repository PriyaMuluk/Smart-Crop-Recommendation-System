#include<stdio.h>
void countSort(int A[],int c[])
{
    
}
int main()
{
   int n;
   printf("enter the no of element");
   scanf("%d",&n);
   int arr[n];
   printf("enter the %d element",n);
   for(int i=0;i<n;i++)
   {
       scanf("\n%d",&arr[i]);
   }
   printf("the accpeted array is");
   for(int i=0;i<n;i++)
   {
       printf("%d",arr[i]);
       
   }
   printf("\n");
   int max=arr[0];
   for(int i=0;i<n;i++)
   {
       if(max<arr[i])
       {
           max=arr[i];
       }
       
       
   }
   printf("the max is %d",max);
   
   
}