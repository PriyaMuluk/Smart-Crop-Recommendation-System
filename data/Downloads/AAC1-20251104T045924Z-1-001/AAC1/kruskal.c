#include<stdio.h>
#define MAX 30
int parent[MAX];
int find(int i)
{
	while(parent[i])
	i=parent[i];
	return i;
}
int join(int i,int j)
{
	if(i!=j)
	{
		parent[j]=i;
		return 1;
	}
	return 0;
}
int main()
{
	int n,i,j,a,b,u,v;
	int edges=1;
	int min,total=0;
	int cost[MAX][MAX];
	
	printf("enter no of vertices");
	scanf("%d",&n);
	
	printf("enter the cost adjacency matrix:\n");
	for(i=0;i<n;i++)
	{
		for(j=0;j<n;j++)
		{
			scanf("%d",&cost[i][j]);
			if(cost[i][i]==0)
			cost[i][j]=9999;
		}
	}
	printf("\nEdges in minimum spannig tree");
	while(edges<n)
	{
		min=9999;
		for(i=0;i<n;i++)
		{
			for(j=0;j<n;j++)
			{
				if(cost[i][j]<min)
				{
					min=cost[i][j];
					a=u=i;
				}
			}
		}
		u=find(u);
		v=find(v);
		
		if(join(u,v))
		{
			printf("Edge %d:(%d->%d)cost=%d\n",edges++,a,b,min);
			total+=min;
		}
		cost[a][b]=cost[b][a]=999;
	}
	printf("\ntotal minimum cost=%d\n",total);
}
