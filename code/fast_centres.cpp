// Fixed-point approximation for preparing candidate centres only.
// No interval arithmetic. Independently re-evaluate all proposed centres.
#include <gmp.h>
#include <vector>
#include <algorithm>
#include <cstddef>
namespace {
struct Int {
    mpz_t z;
    Int(){mpz_init(z);}
    Int(const Int& w)=delete;
    ~Int(){mpz_clear(z);}
    operator mpz_ptr(){return z;}
};
struct Orbit {
    int prec,n;
    std::vector<Int> x,y;
    Int a,b,h,X,P,Y,Q,k,tmp;
    Orbit(int bits,int order):prec(bits),n(order),x(n+1),y(n+1){}
    void down(mpz_ptr v){mpz_tdiv_q_2exp(v,v,prec);}
    void coeffs(){
        for(int m=0;m<n-1;m++){
            mpz_set_ui(a,0);mpz_set_ui(b,0);
            for(int i=0;i<=m;i++)mpz_addmul(a,x[i],y[m-i]);
            mpz_mul_2exp(a,a,1);
            for(int i=0;i<(m+1)/2;i++){
                mpz_addmul(b,y[i],y[m-i]);mpz_submul(b,x[i],x[m-i]);
            }
            mpz_mul_2exp(b,b,1);
            if(!(m&1)){
                mpz_addmul(b,y[m/2],y[m/2]);mpz_submul(b,x[m/2],x[m/2]);
            }
            down(a);down(b);
            mpz_add(a,a,x[m]);mpz_neg(a,a);mpz_sub(b,b,y[m]);
            unsigned den=(m+1)*(m+2);
            mpz_tdiv_q_ui(x[m+2],a,den);mpz_tdiv_q_ui(y[m+2],b,den);
        }
    }
    void eval(std::vector<Int>& c,Int& pos,Int& vel,bool full){
        mpz_set(pos,c[n]);mpz_set_ui(vel,0);
        for(int i=n-1;i>=0;i--){
            if(full){
                mpz_tdiv_q_2exp(vel,vel,2);
                mpz_add(vel,vel,pos);
                mpz_tdiv_q_2exp(pos,pos,2);
            }else{
                mpz_mul(vel,vel,h);down(vel);
                mpz_add(vel,vel,pos);
                mpz_mul(pos,pos,h);down(pos);
            }
            mpz_add(pos,pos,c[i]);
        }
    }
    bool run(mpz_ptr y0,mpz_ptr q0,int den){
        mpz_set_ui(x[0],0);mpz_set(y[0],y0);mpz_set(y[1],q0);
        mpz_mul(a,y0,y0);
        mpz_mul(b,a,y0);down(b);mpz_mul_2exp(b,b,1);mpz_tdiv_q_ui(b,b,3);
        mpz_sub(b,b,a);mpz_submul(b,q0,q0);
        mpz_set_ui(a,0);mpz_setbit(a,2*prec+1);mpz_tdiv_q_ui(a,a,den);mpz_add(a,a,b);
        if(mpz_sgn(a.z)<=0)return false;
        mpz_sqrt(x[1],a);
        bool first=true;
        for(int i=0;i<32;i++){
            coeffs();
            eval(x,X,P,true);
            if(first && mpz_sgn(X.z)<0)first=false;
            else if(!first && mpz_sgn(X.z)>=0){
                mpz_set_ui(h,0);mpz_setbit(h,prec-2);
                for(int j=0;j<13;j++){
                    eval(x,X,P,false);
                    if(mpz_sgn(P.z)<=0)return false;
                    mpz_mul_2exp(a,X,prec);mpz_tdiv_q(a,a,P);mpz_sub(h,h,a);
                    if(mpz_cmpabs_ui(a,1)<=0)break;
                }
                if(mpz_sgn(h.z)<0 || mpz_sizeinbase(h,2)>unsigned(prec-1))return false;
                eval(y,Y,Q,false);
                mpz_set(y0,Y);mpz_set(q0,Q);return true;
            }
            eval(y,Y,Q,true);
            mpz_swap(x[0],X);mpz_swap(x[1],P);mpz_swap(y[0],Y);mpz_swap(y[1],Q);
        }
        return false;
    }
};
}
#ifdef _WIN32
#define EXPORT __declspec(dllexport)
#else
#define EXPORT
#endif
// The caller supplies signed hexadecimal fixed-point integers and buffers
// with at least (precision/4)+32 bytes each.
extern "C" EXPORT int advance(char* y,char* q,int precision,int order,int denominator){
    if(!y||!q||order<10||order>320||denominator<25||precision<64||precision>1200)return 1;
    Int a,b;
    if(mpz_set_str(a,y,16)||mpz_set_str(b,q,16))return 2;
    if(mpz_sizeinbase(a,2)>unsigned(precision)||mpz_sizeinbase(b,2)>unsigned(precision))return 3;
    Orbit orbit(precision,order);
    if(!orbit.run(a,b,denominator))return 4;
    mpz_get_str(y,16,a);mpz_get_str(q,16,b);return 0;
}
