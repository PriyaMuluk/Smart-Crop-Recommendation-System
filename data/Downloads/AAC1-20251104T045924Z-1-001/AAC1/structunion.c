#include<stdio.h>
#include<string.h>
struct student
	{
		int rollno;
		float marks;
		char name[50];
	};
	union Data
	{
		int i;
		float f;
		char str[30];
	};
	
	int main()
	{
		struct student s1;
		s1.rollno=1;
		s1.marks=98.7;
		strcpy(s1.name,"ABC");
		
		printf("Structure output ");
		printf("roll no =%d\n",s1.rollno);
		printf("marks =%f\n",s1.marks);
		printf("name=%s\n",s1.name);
		
		
		union Data d;
	     printf("union output ");
		 d.i=10;
		 printf("d.i =%d\n",d.i);
		 d.f=25;
		 printf("d.i %f\n",d.f);
		 strcpy(d.str,"c programming");
		 printf("name= %s\n\n",d.str);
		 return 0;
	}

