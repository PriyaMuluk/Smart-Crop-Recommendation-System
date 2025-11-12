#include<stdio.h>

#define MAX 10
#define INF 999


int main()
{
	int n;
	int cost[MAX][MAX];
	int visited[MAX]={0};
	int i,j,a,b,u,v,min;
	int total=0,edges=0;
	
	printf("enter number of vertices");
	scanf("%d",&n);
	
	printf("enter cost of adjacency matrix");
	for(i=0;i<n;i++)
	{
		for(j=0;j<n;j++)
		{
			scanf("%d",&cost[i][j]);
		}
	}
	visited[0]=1;
	printf("\nEdge in minimum spanning tree:\n");
	while(edges<n-1)
	{
		min=INF;
		
		for(i=0;i<n;i++)
		{
			if(visited[i])
			{
				for(j=0;j<n;j++)
				{
					if(!visited[j] && cost[i][j]<min)
					{
						min=cost[i][j];
						a=i;
						b=j;
					}
				}
			}
		}
		visited[b]=1;
		total+=min;
		edges++;
		
		printf("Edge %d:(%d->%d)cost=%d\n",edges,a,b,min);
		
	}
	printf("\nTotal min cost=%d\n",total);
}
