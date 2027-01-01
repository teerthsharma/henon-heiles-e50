#include "return.hpp"
#include <iostream>
#include <iomanip>
#include <cstdlib>
#include <string>
using namespace hh;
using namespace std;
int main(int argc,char** argv){
    using T=double;
    T E=argc>1?atof(argv[1]):1./25.;
    int period=argc>2?atoi(argv[2]):1;
    int grid=argc>3?atoi(argv[3]):10;
    T dt=.2;
    vector<Vec<T>> roots;
    cout<<setprecision(15);
    for(int i=-grid;i<=grid;i++)for(int j=-grid;j<=grid;j++){
        Vec<T> z={sqrt(2*E)*i/grid,sqrt(2*E)*j/grid};
        try{
            auto p=fixed<T,22>(z,E,dt,period,1e-12);
            auto w=iterate<T,22>(p,E,dt,period);
            bool old=false;
            for(auto r:roots)if((p-r).norm()<1e-7)old=true;
            if(old||!((w.z-p).norm()<1e-9))continue;
            roots.push_back(p);
            auto a=w.D;
            cout<<p.x<<" "<<p.y<<" tr "<<a.tr()<<" D "<<a.u.x<<" "<<a.s.x<<" "<<a.u.y<<" "<<a.s.y<<" T "<<w.time;
            if(mag(a.tr())>2){
                auto [mu,v]=a.unstable();
                cout<<" mu "<<mu<<" dir "<<v.x<<" "<<v.y;
            }
            cout<<"\n";
        }catch(const domain_error&){}
    }
}
