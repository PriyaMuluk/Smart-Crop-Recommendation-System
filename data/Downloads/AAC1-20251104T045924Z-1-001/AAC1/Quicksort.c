#include<stdio.h>
#include <stdlib.h>

void swap(int *a, int *b)
{
    int temp = *a;
    *a = *b;
    *b = temp;
}

int partition(int arr[], int low, int high)
{
    int pivot = arr[low];  // Pivot is the first element
    int i = low + 1;
    int j = high;

    while (1)
    {
        // Move i to the right until an element greater than pivot is found
        while (i <= high && arr[i] <= pivot)
            i++;

        // Move j to the left until an element smaller than pivot is found
        while (arr[j] > pivot)
            j--;

        if (i < j)
        {
            swap(&arr[i], &arr[j]);
        }
        else
        {
            break;
        }
    }

    swap(&arr[low], &arr[j]); // Place pivot in the correct position
    return j;
}

void quicksort(int arr[], int low, int high)
{
    if (low < high)
    {
        int pi = partition(arr, low, high);
        quicksort(arr, low, pi - 1);
        quicksort(arr, pi + 1, high);
    }
}

int main()
{
    int arr[100], n, i;

    printf("Enter number of elements: ");
    scanf("%d", &n);

    printf("Enter %d elements:\n", n);
    for (i = 0; i < n; i++)
    {
        scanf("%d", &arr[i]);
    }

    quicksort(arr, 0, n - 1);

    printf("Sorted array: ");
    for (i = 0; i < n; i++)
    {
        printf("%d ", arr[i]);
    }
    printf("\n");

    return 0;
}
