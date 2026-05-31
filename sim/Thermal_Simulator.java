import java.io.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;

public class Thermal_Simulator {
    static Thread[] threads;
    static boolean[] sync;
    static double[][][] thread_minimums;

    //num threads used
    static int cores = 16;

    //refrence data
    static double[][] ref_dat;
    static double[][] bef_dat;
    static double[] pha_loss_factor;
    //start internal temperature
    static double int_temp = 25;

    //thermal energy capasity
    static double inn_energy = 47+7+14+19+15; // J/°C
    static double wod_energy_c = 2.100; // J/(g·°C)
    static double pha_energy_c = 1.750; // J/(g·°C)
    //material density
    static double wod_dens = 0.050; // g/cm^3
    static double pha_dens = 1.200; // g/cm^3

    //outer structure length
    static double pha_l = 0.2 /100; //m

    //thermal conductivity
    static double pha_c = 0.15; // W/(m·K)
    static double wod_c = 0.035; // W/(m·K)

    //payload heating
    static double pay_heat = 0.5; // watt

    //scaling factor of internal volume
    static double x_rat = 1;
    static double y_rat = (2/9.5);
    static double z_rat = (5.5/9.5);

    //what data set is used
    static int dat = 1;

    //how much of the data is used 1 in every x
    static int skipps = 0;

    //sim start, stop, and itteration

    static double wod_l_start = 0.1;
    static double wod_l_stop = 5;
    static double iter_wod = 0.1;

    static double scale_start = 7;
    static double scale_stop = 15;
    static double iter_scale = 0.1;

    /*
   static double wod_l_start = 2.2;
   static double wod_l_stop = 2.3;
   static double iter_wod = 0.1;

   static double scale_start = 9.5;
   static double scale_stop = 9.6;
   static double iter_scale = 0.1;
    */
    //scaling internal mass base volume
    static double hotpants_volume = x_rat*y_rat*z_rat*9.5*9.5*9.5;

    public static void main(String[] args) throws InterruptedException, IOException {

        String path1 = "data_andesnes.csv";
        String path2 = "bef_data.csv";
        String path3 = "DATA_THEODOR.csv";
        String path4 = "pha_loss_c.txt";

        try {
            // Read the entire file as a String
            String content = Files.readString(Path.of(path4));
            String[] temp = content.split("L");
            pha_loss_factor = new double[temp.length];
            for (int j = 0; j < temp.length; j++) {
                pha_loss_factor[j] = Double.parseDouble(temp[j]);
            }
        } catch (IOException e) {
            e.printStackTrace();
        }

        String[] dats = new String[]{path1,path3};

        ref_dat = read(dats[dat], 0, skipps+1);
        bef_dat = read(path2, 1, 0);

        threads = new Thread[cores];

        int x_n = (int) ((wod_l_stop+1-wod_l_start)/iter_wod);
        int y_n = (int) ((scale_stop+1-scale_start)/iter_scale);
        thread_minimums = new double[x_n][y_n][3];

        for (int k = 0; k < cores; k++) {
            sim_init(k);
        }
        for (int k = 0; k < cores; k++) {
            threads[k].start();
        }
        for (int k = 0; k < cores; k++) {
            threads[k].join();
        }
        System.out.println("fin");
        String filename = "minoutputs.txt";
        if(thread_minimums != null) {
            try (BufferedWriter writer = new BufferedWriter(new FileWriter(filename))) {
                for (int k = 0; k < thread_minimums.length; k++) {
                    for (int kk = 0; kk < thread_minimums.length; kk++) {
                        if(thread_minimums[k][kk][2] > 0.2 && thread_minimums[k][kk][1] > 0.2) {
                            String out = thread_minimums[k][kk][0] + "L" + thread_minimums[k][kk][2] + "L" + thread_minimums[k][kk][1];
                            writer.write(out);
                            writer.newLine();
                        }
                    }
                }
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
    }
    public static double avrage_ploss(int n, int m_ran){
        double output = 0;
        int num = 0;
        for (int i = n-m_ran; i < n+m_ran+1; i++) {
            if(i >= 0){
                if (i <= pha_loss_factor.length-1){
                    output += pha_loss_factor[i];
                    num++;
                }
            }
        }
        return output/num;
    }
    public static double[][] read(String path, int type, int skips){
        String line = "";
        int num_lines = 0;
        int skip;
        if(type == 0) {
            skip = 21;
        }
        else{
            skip = 0;
        }
        int n = 0;
        try (BufferedReader br = new BufferedReader(new FileReader(path))) {
            while ((line = br.readLine()) != null) {
                String[] values = line.split(",");
                if (skip < 0) {
                    if (type == 0) {
                        if (values.length > 22) {
                            if (values[3] != "" && values[5] != "" && values[6] != "" && values[7] != "" && values[8] != "" && values[21] != "" && values[23] != "") {
                                if(n % skips == 0) {
                                    num_lines++;
                                }
                                n++;
                            }
                        }
                    }
                    else{
                        num_lines++;
                    }
                }
                else{
                    skip--;
                }
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
        double[][] temp_data;
        if (type == 0) {
            temp_data = new double[7][num_lines];
            skip = 21;
        }
        else{
            temp_data = new double[3][num_lines];
            skip = 0;
        }

        n = 0;
        double s_time = 0;
        int nn = 0;
        try (BufferedReader br = new BufferedReader(new FileReader(path))) {
            System.out.println(path);
            while ((line = br.readLine()) != null) {
                String[] values = line.split(",");
                if (skip < 0) {
                    if (type == 0) {
                        if (values.length > 22) {
                            if (values[3] != "" && values[5] != "" && values[6] != "" && values[7] != "" && values[8] != "" && values[21] != "" && values[23] != "") {
                                if(nn % skips == 0) {
                                    String[] temp = values[3].split("T");
                                    temp = temp[1].split(":");
                                    temp[2] = temp[2].substring(0, temp[2].length() - 1);
                                    double tim = Double.parseDouble(temp[0])*60*60 + Double.parseDouble(temp[1])*60 + Double.parseDouble(temp[2]);
                                    if (n == 0){
                                        s_time = tim;
                                    }
                                    temp_data[0][n] = tim-s_time;                           //time
                                    temp_data[1][n] = Double.parseDouble(values[5]);        //external sensor
                                    temp_data[2][n] = Double.parseDouble(values[6]);        //pha sensor
                                    temp_data[3][n] = Double.parseDouble(values[7]);        //mid_wood sensor
                                    temp_data[4][n] = Double.parseDouble(values[8]);        //under circuitboard sensor
                                    temp_data[5][n] = Double.parseDouble(values[21]);       //battery sensor
                                    temp_data[6][n] = Double.parseDouble(values[23])/100;   //pressure hPA
                                    n++;
                                }
                                nn++;

                            }
                        }
                    }
                    else{
                        temp_data[0][n] = Double.parseDouble(values[2]); //outside temp
                        temp_data[1][n] = Double.parseDouble(values[3]); //pressure hPA
                        temp_data[2][n] = Double.parseDouble(values[1]); //humid
                        n++;
                    }
                }
                else{
                    skip--;
                }
            }
        } catch (IOException e) {
            e.printStackTrace();
        }

        return temp_data;
    }
    public static double volume(double scale, double L) {
        double x = x_rat * scale;
        double y = y_rat * scale;
        double z = z_rat * scale;

        double t1 = 2*L*(x*y + y*z + z*x);
        double t2 = 3.14*L*L*(x+y+z);
        double t3 = (4/3)*3.14*L*L*L;

        return t1+t2+t3;
    }
    public static double areal(double scale, double L) {
        double x = x_rat * scale / 100;
        double y = y_rat * scale / 100;
        double z = z_rat * scale / 100;

        double t1 = 2*(x*y + y*z + z*x);
        double t2 = 4*3.14*L*L;
        double t3 = 2*3.14*L*(x+y+z);
        return t1+t2+t3;
    }
    public static void sim_init(int id) {
        threads[id] = new Thread(new Runnable() {
            private int id;
            public Runnable init(int id) {
                this.id = id;
                return this;
            }
            @Override
            public void run() {

                double minnmax = -100;
                double minnminn = 100;
                String minnminn_cor = " ";
                String minn_cor = " ";
                String maxx_cor = " ";
                int op_x = id;
                for (double wod_l = wod_l_start+iter_wod*id; wod_l < wod_l_stop; wod_l+= iter_wod*cores) {
                    double wod_l_m = wod_l / 100;
                    int op_y = 0;
                    for (double scale = scale_start; scale < scale_stop; scale+= iter_scale) {
                        double[][] ouput = new double[3][ref_dat[0].length];
                        double V_i = volume(scale,wod_l);
                        double V_o = volume(scale,wod_l+pha_l*100)-V_i;
                        double A_i = areal(scale,wod_l_m);
                        double A_o = areal(scale,wod_l_m+pha_l);
                        double pha_cap = pha_energy_c * V_o * pha_dens;
                        double pha_energy = pha_cap * int_temp;

                        double x = x_rat * scale / 100;
                        double y = y_rat * scale / 100;
                        double z = z_rat * scale / 100;
                        A_i = (A_i + (x*y*2+x*z*2+y*z*2)*2)/3;
                        // scaling internal cappasity with size assuming the same interal density as in hottpants
                        double thread_inn_energy = inn_energy * (x_rat*y_rat*z_rat*scale*scale*scale)/hotpants_volume;
                        double int_energy = thread_inn_energy * int_temp;

                        double innside_temp = int_energy / thread_inn_energy;
                        double q = wod_l_m / wod_c + (pha_l/100) / pha_c;
                        int outside_index = 0;
                        double next_time = ref_dat[0][0];
                        double minn = 100;

                        for (int n = 1; n < ref_dat[0].length; n++) {
                            double outside_temp = 0;
                            if(ref_dat[6][n] > bef_dat[1][outside_index]){
                                outside_index--;
                            }
                            if(outside_index < 0){
                                outside_index = 0;
                            }
                            if(ref_dat[6][n] < bef_dat[1][outside_index]){
                                outside_index++;
                            }
                            if(outside_index > bef_dat[1].length-1){
                                outside_index = bef_dat[1].length-1;
                            }
                            if(outside_index > 0){
                                outside_temp = (ref_dat[6][n]-bef_dat[1][outside_index])*(bef_dat[0][outside_index-1]-bef_dat[0][outside_index])/(bef_dat[1][outside_index-1]-bef_dat[1][outside_index]) + bef_dat[0][outside_index];
                            }

                            double prev_time = next_time;
                            next_time = ref_dat[0][n];

                            double time_unit = next_time-prev_time;

                            innside_temp = int_energy / thread_inn_energy;

                            double temp_dif = innside_temp - pha_energy / pha_cap;//-10.65;

                            if(next_time / 60 < 23) {
                                temp_dif+= -5;
                            }
                            if(next_time / 60 > 55 && next_time / 60 < 120) {
                                temp_dif+= -7.4;
                            }
                            if(next_time / 60 > 130) {
                                temp_dif+= +7;
                            }
                            double inside_loss = -A_i * temp_dif / q + pay_heat;


                            if(next_time / 60 < 23){
                                temp_dif = pha_energy/pha_cap - outside_temp+7.5;
                            }
                            else{
                                temp_dif = pha_energy/pha_cap - outside_temp-4;
                            }

                            double pha_loss = A_o * temp_dif * avrage_ploss(n,0) ;
                            double S_en = 0;
                            if(next_time / 60 > 43){
                                S_en=1;
                            }
                            if(next_time / 60 > 130){
                                S_en=0;
                            }
                            double solar = 0.90*A_o*20 *S_en;


                            int_energy += inside_loss * time_unit;
                            if((pha_loss > -1000 && pha_loss < 1000) || next_time/60 > 20) {
                                pha_energy += (pha_loss + solar-inside_loss*pha_c) * time_unit;
                            }


                            if(Math.abs(scale- 9.5) <0.001 && (Math.abs(wod_l - 2.2) < 0.001 && n % 30 == 0)){
                                System.out.println(next_time/60+" | "+ref_dat[4][n] + " | " + int_energy / inn_energy);
                            }



                            ouput[0][n] = int_energy / thread_inn_energy;
                            ouput[1][n] = pha_energy / pha_cap;
                            ouput[2][n] = next_time;

                            if (int_energy / thread_inn_energy < minn && (next_time/60 < 100 && next_time/60 > 10)){
                                minn = int_energy / thread_inn_energy;
                                minn_cor = wod_l + " | " + scale;
                            }

                        }
                        if (minnmax < minn){
                            minnmax = minn;
                            maxx_cor = minn_cor;
                        }
                        if(minnminn > minn){
                            minnminn = minn;
                            minnminn_cor = minn_cor;
                        }

                        synchronized(thread_minimums){
                            thread_minimums[op_x][op_y] = new double[]{minn, scale, wod_l};
                            System.out.println(minn +"  |  "+ (wod_l) + "  |  " + (scale));
                        }

                        String filename = "outs/output" + (wod_l) + "_" + (scale) + ".txt";

                        if(ouput != null) {
                            try (BufferedWriter writer = new BufferedWriter(new FileWriter(filename))) {
                                for (int k = 0; k < ouput[0].length; k++) {
                                    String out = ouput[0][k] + "L" + ouput[1][k]+ "L" + ouput[2][k];
                                    writer.write(out);
                                    writer.newLine();
                                }
                            } catch (IOException e) {
                                e.printStackTrace();
                            }
                        }

                        op_y ++;
                    }
                    op_x += cores;

                    //System.out.println(minn + " | " + minn_cor + " | " + id + " | min");
                }
                /*
                if(minnmax > -100) {
                    System.out.println(minnmax + " | " + maxx_cor + " | " + id + " | minnmax");
                }
                if(minnmax < 100) {
                    System.out.println(minnminn + " | " + minnminn_cor + " | " + id + " | minnminn");
                }
                 */
            }
        }.init(id));
    }
}


