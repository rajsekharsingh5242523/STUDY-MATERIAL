import java.io.*;
import java.util.*;


class PriceProcessor{

    void writePrices(String source){
    
        Scanner input = new Scanner(System.in);
        int num  = input.nextInt(); 

        try(FileWriter fwrite = new FileWriter(source)){

            for(int i = 0 ;i < num;i++){
                Double  holder = input.nextDouble (); 
                fwrite.write(holder);
            }

        }catch(Exception e){
            System.out.println(e);
        }

        }

    

        void copyAndDisplayPrices (String source,String  destinatio){


            try{

                FileReader fread = new FileReader(source);
                
                int i;

                while(( i = fread.read()) != -1 ){
                    System.out.print((double)i);
                }

                System.out.print("DONE reading ");


            }catch(Exception e ){
                System.out.println(e);
            }

        } 


};


class Main {
    public static void main(String[] args) throws IOException {
        PriceProcessor processor = new PriceProcessor();
        String source = "prices.txt";
        String destination = "tax.txt";
        processor.writePrices(source);
        processor.copyAndDisplayPrices(source, destination);
    }
}