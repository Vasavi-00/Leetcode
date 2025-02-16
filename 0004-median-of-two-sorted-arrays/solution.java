class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
      int  m=nums1.length;
       int  n=nums2.length;
        int[] arr=new int[m+n];
        int i;
        for(i=0;i<m+n;i++){
            if(i<m){arr[i]=nums1[i];}
            else{arr[i]=nums2[m+n-i-1];}
        }
int temp,j;
for(i=0;i<m+n;i++){
  for(j=0;j<m+n;j++){
    if(arr[i]<arr[j]){
      temp=arr[i];
      arr[i]=arr[j];
      arr[j]=temp;}
}
}
for(i=0;i<m+n;i++){
System.out.println(arr[i]);}
int res=m+n;
if(res%2==0)
  {
   double o=(arr[res/2]+arr[(res/2) -1]);
  return o/2;
}
else{return arr[res/2];}
}
}


class Main{
    public static void main(String[] args){
        Solution obj=new Solution();
        int[] a={1,2};
        int[] b={3,4};
        obj.findMedianSortedArrays(a,b);
}
}
