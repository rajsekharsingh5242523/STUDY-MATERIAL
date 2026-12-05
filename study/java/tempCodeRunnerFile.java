import java.util.*;

class Main{

    public static void main(String args[]){

        ArrayList <Integer > holder = new ArrayList<>();

        Scanner input = new Scanner(System.in);
        int user = input.nextInt();
        for(int i = 0 ; i < user ; i++){
            int num = input.nextInt();
            holder.add(num);
        }

        Iterator <Integer> it = holder.iterator();

        for(int i  =  0 ; i < user ;i++){
            if(i % 2 == 0){
                it.remove();
            }
        }

    }


}