#include<stdio.h>
#include<stdlib.h>

int max(int a,int b)
{
	return(a>b)?a:b;
	
}

int knapsack(int k,int wt[],int val[],int n)
{
	int dp[n+1][k+1];
	
	int i,w;

	
	for(i=0;i<=n;i++)
	{
	
	for(w=0;w<=k;w++)
	{
		if(i==0 || w==0)
		dp[i][w]=0;
		else if(wt[i-1]<=w)
		  dp[i][w]=max(val[i-1]+dp[i-1][w-wt[i-1]],dp[i-1][w]);
		  else
		  dp[i][w]=dp[i-1][w];
	}
}
return dp[n][k];



}

int main()
{
	int n,k,i;
	printf("enter number of items");
	scanf("%d",&n);
	
	int val[n],wt[n];
	
	for(i=0;i<n;i++)
	{
		printf("enter values and weight of items %d",i+1);
		scanf("%d %d",&val[i],&wt[i]);
	}
	printf("enter maximum weight capacity of knapsack");
	scanf("%d",&k);
	
	int result=knapsack(k,wt,val,n);
	printf("Maximum values in 0/1 knapsack =%d\n",result);
	return 0;
}
