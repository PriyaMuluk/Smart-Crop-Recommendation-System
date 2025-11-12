#include<stdio.h>
#include<limits.h>

#define MAX 20
#define INF 9999

void dijkstra(int n,int graph[MAX][MAX],int start)
{
	int dist[MAX],visited[MAX],parent[MAX];
	
	for(int i=1;i<=n;i++)
	  {
		dist[i]=(graph[start][i]==0 && i!=start)?INF:graph[start][i];
		visited[i]=0;
		parent[i]=(dist[i]!=INF && i!=start)?start:-1;
	   
	 }
	dist[start]=0;
	visited[start]=1;
	
	for(int count=1;count<n;count++)
	{
		int minDist=INF,u=-1;
		
		for(int i=1;i<=n;i++)
		{
			if(!visited[i] && dist[i]<minDist)
			{
				minDist=dist[i];
				u=i;
			}
		}
		if(u==-1)
		break;
		visited[u]=1;
		
		for(int v=1;v<=n;v++)
		{
			if(visited[v] && graph[u][v]!=0 && dist[u]+graph[u][v]<dist[v])
			{
				dist[v]=dist[u]+graph[u][v];
				parent[v]=u;
			}
		}
		
	}
	printf("\n shortest distance from vertex %d\n",start);
	
	for(int i=1;i<=n;i++)
	if(i==start)
	continue;
	if(dist[i]==INF)
	{
		printf("vertex %d->no path\n",i);
	}
	else
	{
		printf("vertex %d->Distance=%d path=",i,dist[i]);
		int path[MAX],idx=0;
		int j=i;
		while(j!=-1)
		{
			path[idx++]=j;
			j=parent[j];
		}
		for(int k=idx-1;k>=0;k--)
		{
			printf("%d",path[k]);
			if(k>0) printf("->");
		}
		printf("\n");
	}
}
}


int main()
{
	int n,start;
	int graph[MAX][MAX];
	
	printf("enter number of vertex");
	scanf("%d",&n);
	
	printf("enter adjacency matrix (0 for no edge):\n");
	for(int i=1;i<=n;i++)
	{
	for(int j=1;j<=n;j++)
	{
		scanf("%d",&graph[i][j]);
    }
	}
	printf("enter staring vertex(1 to %d)",n);
	scanf("%d",&start);
	
	dijkstra(n,graph,start);
	
	return 0;
}
