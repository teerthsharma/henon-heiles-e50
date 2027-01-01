#pragma once
// Independent, nonvalidated Taylor and variational return maps for candidate
// exploration. Only a separate interval replay can certify a covering.
#include <cmath>
#include <array>
#include <stdexcept>
#include <algorithm>
#include <vector>
#include <utility>
#include <quadmath.h>
namespace hh {
using quad=__float128;
inline double root(double x){return std::sqrt(x);}
inline long double root(long double x){return std::sqrt(x);}
inline quad root(quad x){return sqrtq(x);}
template<class T>T sq(T x){return x*x;}
template<class T>T mag(T x){return x<0?-x:x;}
template<class T>struct Vec{
    T x=0,y=0;
    Vec operator+(Vec q)const{return {x+q.x,y+q.y};}
    Vec operator-(Vec q)const{return {x-q.x,y-q.y};}
    Vec operator-()const{return {-x,-y};}
    Vec operator*(T t)const{return {x*t,y*t};}
    Vec operator/(T t)const{return {x/t,y/t};}
    T cross(Vec q)const{return x*q.y-y*q.x;}
    T dot(Vec q)const{return x*q.x+y*q.y;}
    T norm()const{return root(x*x+y*y);}
    Vec unit()const{return *this/norm();}
    Vec perp()const{return {-y,x};}
};
template<class T>struct Mat{
    Vec<T> u={1,0},s={0,1};  // columns
    Vec<T> operator*(Vec<T> q)const{return u*q.x+s*q.y;}
    Mat operator*(Mat m)const{return {*this*m.u,*this*m.s};}
    T det()const{return u.cross(s);}
    T tr()const{return u.x+s.y;}
    Mat inv()const{T d=det();return {{s.y/d,-u.y/d},{-s.x/d,u.x/d}};}
    Mat shift(T v)const{return {{u.x+v,u.y},{s.x,s.y+v}};}
    std::pair<T,Vec<T>> unstable()const{
        T a=tr()/2;
        if(mag(a)<=1)throw std::domain_error("elliptic multiplier");
        T mu=a+(a>0?1:-1)*root(a*a-1);
        Vec<T> e={s.x,mu-u.x},q={mu-s.y,u.y};
        return {mu,(e.dot(e)>q.dot(q)?e:q).unit()};
    }
};
template<class T>struct Jet {
    T v=0,a=0,b=0;
    Jet operator+(Jet q)const{return {v+q.v,a+q.a,b+q.b};}
    Jet operator-(Jet q)const{return {v-q.v,a-q.a,b-q.b};}
    Jet operator-()const{return {-v,-a,-b};}
    Jet operator*(Jet q)const{return {v*q.v,a*q.v+v*q.a,b*q.v+v*q.b};}
    Jet operator*(T t)const{return {v*t,a*t,b*t};}
};
template<class T>struct Image{
    Vec<T> z;
    Mat<T> D;
    T time,energy_error;
};
template<class T,int N,bool deriv=true>Image<T> next(Vec<T> z,T E,T dt,int crossing=2){
    // x'' = -x - 2xy, y'' = -y - x² + y². Positive x velocity
    // on departure. We use zero crossings as events, never a fixed-time map.
    T h=2*E-z.x*z.x-z.y*z.y+T(2)*z.x*z.x*z.x/3;
    if(!(h>0 && z.x<1 && dt>0 && dt<=T(.5))) throw std::domain_error("outside section or invalid step");
    T px=root(h);
    using J=std::conditional_t<deriv,Jet<T>,T>;
    J x[N+1],y[N+1];
    if constexpr(deriv){
        x[0]={0,0,0};x[1]={px,(z.x*z.x-z.x)/px,-z.y/px};
        y[0]={z.x,1,0};y[1]={z.y,0,1};
    }else{x[0]=0;x[1]=px;y[0]=z.x;y[1]=z.y;}
    auto val=[](J x)->T{if constexpr(deriv)return x.v;else return x;};
    auto value=[](J* a,T t){
        J w=a[N],v={};
        for(int i=N-1;i>=0;--i){v=v*t+w;w=w*t+a[i];}
        return std::make_pair(w,v);
    };
    static const auto scales=[]{
        std::array<T,N> inv{};
        for(int k=0;k<N;++k)inv[k]=T(1)/T((k+1)*(k+2));
        return inv;
    }();
    int sign=1;T elapsed=0;
    while(elapsed<T(40)){
        for(int k=0;k<N-1;++k){
            J xy={},diff={};
            for(int j=0;j<=k;++j)xy=xy+x[j]*y[k-j];
            for(int j=0;j<(k+1)/2;++j)diff=diff+(y[j]*y[k-j]-x[j]*x[k-j]);
            diff=diff+diff;
            if(!(k&1))diff=diff+(y[k/2]*y[k/2]-x[k/2]*x[k/2]);
            x[k+2]=(-x[k]-(xy+xy))*scales[k];
            y[k+2]=(diff-y[k])*scales[k];
        }
        auto [xn,pn]=value(x,dt);
        if(sign*val(xn)<=0){
            sign=-sign;
            if(!--crossing){
                T t=dt;
                for(int i=0;i<9;++i){
                    auto [q,p]=value(x,t);T corr=val(q)/val(p);T now=t-corr;
                    if(now==t)break;
                    t=now;
                }
                if(!(t>=-T(1e-9)&&t<=dt+T(1e-9)))throw std::domain_error("bad event time");
                auto [q,p]=value(x,t);auto [r,w]=value(y,t);
                T X=val(q),P=val(p),Y=val(r),Q=val(w);
                T err=(P*P+Q*Q+X*X+Y*Y)/2+X*X*Y-Y*Y*Y/3-E;
                Mat<T> D;
                if constexpr(deriv){
                    // Correct the fixed-time derivative by dT = -dx/px.
                    T acc=Y*Y-Y-X*X,ta=-q.a/P,tb=-q.b/P;
                    D={{r.a+Q*ta,w.a+acc*ta},{r.b+Q*tb,w.b+acc*tb}};
                }
                return {{Y,Q},D,t+elapsed,err};
            }
        }
        auto [yn,wn]=value(y,dt);
        x[0]=xn;x[1]=pn;y[0]=yn;y[1]=wn;elapsed+=dt;
    }
    throw std::domain_error("no return");
}
template<class T,int N> Image<T> iterate(Vec<T> z,T E,T step,int m){
    Mat<T> A;T elapsed=0,err=0;
    for(int i=0;i<m;++i){auto w=next<T,N>(z,E,step);A=w.D*A;z=w.z;elapsed+=w.time;err=std::max(err,mag(w.energy_error));}
    return {z,A,elapsed,err};
}
template<class T,int N>Vec<T> fixed(Vec<T> z,T E,T dt,int period,T tol,int niter=22){
    for(int k=0;k<niter;++k){
        auto [p,A,t,err]=iterate<T,N>(z,E,dt,period);
        auto dz=A.shift(-1).inv()*(p-z);z=z-dz;
        if(dz.norm()<=tol)return z;
    }
    throw std::domain_error("Newton failed");
}
} // namespace hh
