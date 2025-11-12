#include<stdio.h>
#include<stdlib.h>
//topologocal
#define MAX 100

int adj[MAX][MAX];
int visited[MAX];
int stack[MAX];
int top=-1;

void push(int v)
{
	stack[++top]=v;
}

void printorder()
{
	printf("\ntopological order");
	while(top!=-1)
	printf("%d",stack[top--]);
	
}
void dfs(int v,int n)
{
	int i;
	visited[v]=1;
	for( i=0;i<n;i++)
	{
		if(adj[v][i]==1 && !visited[i])
		dfs(i,n);
	}
	push(v);
}

int main()
{
	int n,edges,i;
	printf("enter number of vertices");
	scanf("%d",&n);
	
	printf("enter number of edges");
	scanf("%d",&edges);
	
	for(i=0;i<edges;i++)
	{
		int u,v;
		scanf("%d%d",&u,&v);
		adj[u][v]=1;
	}
	
	for(i=0;i<n;i++)
	visited[i]=0;
	
	for(i=0;i<n;i++)
	{
		if(!visited[i])
		dfs(i,n);
	}
	printorder();
	return 0;
}
