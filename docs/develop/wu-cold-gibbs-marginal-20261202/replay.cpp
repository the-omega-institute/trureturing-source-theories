#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>

#ifdef NDEBUG
#error "Build the replay with assertions enabled"
#endif

using Int = std::int64_t;
using Wide = __int128_t;
constexpr Int scale = Int(1) << 37;

Int narrow(Wide x) {
    if (x < INT64_MIN || x > INT64_MAX) throw std::overflow_error("dyadic range");
    return static_cast<Int>(x);
}

Int down(Wide x, Int y) {
    assert(y > 0);
    const auto quotient = x/y;
    return narrow(quotient - (x < 0 && x%y != 0));
}

Int up(Wide x, Int y) {
    assert(y > 0);
    const auto quotient = x/y;
    return narrow(quotient + (x > 0 && x%y != 0));
}

struct I {
    Int lo, hi;
    I(Int n = 0): lo(narrow(Wide(n)*scale)), hi(lo) {}
    I(Int lower, Int upper): lo(lower), hi(upper) { assert(lo <= hi); }
};

I operator+(I a, I b) { return {narrow(Wide(a.lo)+b.lo), narrow(Wide(a.hi)+b.hi)}; }
I operator-(I a) { return {narrow(-Wide(a.hi)), narrow(-Wide(a.lo))}; }
I operator-(I a, I b) { return a+(-b); }

I operator*(I a, I b) {
    const Wide v[] = {Wide(a.lo)*b.lo, Wide(a.lo)*b.hi, Wide(a.hi)*b.lo, Wide(a.hi)*b.hi};
    return {down(*std::min_element(v,v+4),scale),up(*std::max_element(v,v+4),scale)};
}

I operator/(I a, I b) {
    assert(b.lo > 0);
    const Int den_lo = a.lo < 0 ? b.lo : b.hi;
    const Int den_hi = a.hi > 0 ? b.lo : b.hi;
    return {down(Wide(a.lo)*scale,den_lo),up(Wide(a.hi)*scale,den_hi)};
}

I sq(I a) {
    const Wide low = Wide(a.lo)*a.lo;
    const Wide high = Wide(a.hi)*a.hi;
    const Wide minimum = a.lo <= 0 && a.hi >= 0 ? 0 : std::min(low,high);
    return {down(minimum,scale),up(std::max(low,high),scale)};
}

I cube(I a) { return a*sq(a); }
I left(I a) { return {a.lo,a.lo}; }
I right(I a) { return {a.hi,a.hi}; }
I nonnegative(I a) { return {std::max(Int(0),a.lo),a.hi}; }

I unit(I a) { return {std::max(Int(0),a.lo),std::min(scale,a.hi)}; }

Int root_floor(Int x, int n) {
    assert(x >= 0 && (n != 3 || x <= 4097*scale));
    const Wide target = Wide(x)*scale*(n == 3 ? scale : 1);
    auto power = [n](Int k) -> Wide { return Wide(k)*k*(n == 3 ? k : 1); };
    Int lo=0, hi=(n == 3 ? 32 : 16384)*scale;
    assert(power(hi) > target);
    while (hi-lo > 1) {
        const Int mid=lo+(hi-lo)/2;
        if (power(mid) <= target) lo=mid;
        else hi=mid;
    }
    return lo;
}

I root(I a, int n) {
    const Int lo = root_floor(a.lo,n);
    const Int hi = root_floor(a.hi,n);
    const Wide target = Wide(a.hi)*scale*(n == 3 ? scale : 1);
    const Wide power = Wide(hi)*hi*(n == 3 ? hi : 1);
    return {lo,hi+(power != target)};
}
I sroot(I a) { return root(a,2); }
I croot(I a) { return root(a,3); }

I log_octave(I a) {
    assert(a.lo >= scale && a.hi <= 2*scale);
    const I z = (a-1)/(a+1);
    const I z2 = sq(z);
    I power = z, sum = z;
    for (int j=1; j<13; ++j) {
        power = power*z2;
        sum = sum+power/(2*j+1);
    }
    const I tail = 2*power*z2/(I(27)*(1-z2));
    return 2*sum + I(0,tail.hi);
}

const I log_two = log_octave(2);
const I alpha = I(255)/(1456*log_two);
const I mass = 4097;

I log_point(Int a) {
    assert(a > 0);
    int octave = 0;
    I residual(a,a);
    while (residual.hi > 2*scale) { residual = residual/2; ++octave; }
    while (residual.lo < scale) { residual = 2*residual; --octave; }
    return log_octave(residual)+octave*log_two;
}

I logarithm(I a) { return {log_point(a.lo).lo,log_point(a.hi).hi}; }

I kl_point(I w) {
    const I v=mass-w;
    return w*logarithm(9*w/mass)+v*logarithm(9*v/(8*mass));
}

I kl_upper(I w) { return I(0,std::max(kl_point(left(w)).hi,kl_point(right(w)).hi)); }

I scalar_entropy_point(I a, I b) {
    if (!a.hi || !b.hi) return 0;
    const I total=a+b;
    // Stable near zero, with each logarithm multiplied by its own mass.
    return a*(logarithm(total)-logarithm(a))+b*(logarithm(total)-logarithm(b));
}

struct SpectralBlock { I eig[2], x[2], sine, cosine; };

SpectralBlock spectral(I low, I high, I off, I det) {
    const I gap = high-low;
    assert(gap.lo > 0);
    const I delta = sroot(sq(gap)+4*sq(off));
    const I top = (low+high+delta)/2;
    const I bottom = det/top;
    const I ratio = 2*off/(delta+gap);
    const I cosine = 1/sroot(1+sq(ratio));
    return {{bottom,top},{croot(bottom),croot(top)},ratio*cosine,cosine};
}

using Matrix = std::array<std::array<I,4>,4>;

Matrix terms(const Matrix &J, const std::array<I,4> &f, I u, I v) {
    Matrix out{};
    for (int i=0; i<4; ++i) {
        for (int j=i; j<4; ++j) {
            for (int k=0; k<4; ++k) {
                const I direct = i==j ? sq(J[i][k]) : J[i][k]*J[j][k];
                const I reverse = i==j ? sq(J[k][i]) : J[k][i]*J[k][j];
                out[i][j] = out[i][j]+f[k]*(u*direct+v*reverse);
            }
            out[j][i] = out[i][j];
        }
    }
    return out;
}

struct EdgeData { I l, n, qa, na, qb, nb; };

EdgeData edge(I x, I y) {
    const I m(std::max(x.lo,y.lo),std::max(x.hi,y.hi));
    const I a = m.lo > 0 ? unit(x/m) : I(0,scale);
    const I b = m.lo > 0 ? unit(y/m) : I(0,scale);
    const I sum = sq(a)+a*b+sq(b);
    const I denominator(std::max(scale,sum.lo),sum.hi);
    const I factor = 3*sq(denominator);
    const I qa = m*a*cube(b)*(2*a+b)/factor;
    const I qb = m*b*cube(a)*(2*b+a)/factor;
    const I na = sq(m)*sq(a)*cube(b)*(a+2*b)/factor;
    const I nb = sq(m)*sq(b)*cube(a)*(b+2*a)/factor;
    const I prod = a*b;
    const I l = m*prod*sroot(prod)/denominator;
    return {l,(x+y)*l,qa,na,qb,nb};
}

I warm_cell(I x, I y) { return sq(2*x-y)*(2*x+y)/4; }

bool positive(Matrix matrix) {
    // Place the high/high coherence first as a pivot.
    constexpr int order[] = {3,2,0,1};
    for (int k=0; k<4; ++k) {
        const int p = order[k];
        if (matrix[p][p].lo <= 0) return false;
        for (int l=k+1; l<4; ++l) {
            const int i=order[l];
            for (int m=l; m<4; ++m) {
                const int j=order[m];
                const I product = i==j ? sq(matrix[p][i]) : matrix[p][i]*matrix[p][j];
                matrix[i][j] = matrix[i][j]-product/matrix[p][p];
                matrix[j][i] = matrix[i][j];
            }
        }
    }
    return true;
}

using Box = std::array<I,3>;

// The second chart has B as the active determinant constraint.
bool check(const Box &box, bool second_chart) {
    const auto [p,z,h] = box;
    const I k = second_chart ? unit(1-p*(1-z)) : unit((1-p)*z);
    const I l0=4096*p, l1=4096*(1-p);
    const I active = second_chart ? (1-k)*l1 : k*l0;
    const I h3 = cube(h);
    const I off = sroot(active*unit(1-h3));
    const I det_active = active*h3;
    const I det_other = det_active + 4096*(second_chart ? p*z : (1-p)*(1-z));
    const auto A = spectral(k,l0,off,second_chart ? det_other : det_active);
    const auto B = spectral(1-k,l1,off,second_chart ? det_active : det_other);

    const auto [a0,a1] = A.x;
    const auto [b0,b1] = B.x;
    const I c=A.cosine, s=A.sine, d=B.cosine, t=B.sine;
    const I cos_sum=c*d-s*t, sin_sum=s*d+c*t;
    const I mix=unit(sq(sin_sum));
    const I diag_cost=warm_cell(a0,b0)+warm_cell(a1,b1);
    const I off_cost=warm_cell(a0,b1)+warm_cell(a1,b0);
    const I W = (1-mix)*diag_cost+mix*off_cost-alpha*kl_upper(k+l0);
    const I Wlow(std::max(Int(0),W.lo),std::max(Int(0),W.lo));

    const std::array<I,4> x{a0,a1,b0,b1}, x2{sq(a0),sq(a1),sq(b0),sq(b1)};
    const Matrix Jcold{{
        {{-c*s,sq(c),0,0}},{{-sq(s),c*s,0,0}},
        {{0,0,-d*t,-sq(d)}},{{0,0,sq(t),d*t}}
    }};
    const Matrix Jwarm{{
        {{0,0,cos_sum,-sin_sum}},{{0,0,sin_sum,cos_sum}},
        {{0,0,0,0}},{{0,0,0,0}}
    }};
    const I ga=I(9)/(4*4097);
    const Matrix cold_n=terms(Jcold,x,256*ga,16*ga), cold_q=terms(Jcold,x2,16*ga,256*ga);
    const Matrix warm_n=terms(Jwarm,x,1,I(1)/2), warm_q=terms(Jwarm,x2,I(1)/2,1);
    Matrix N{},Q{},matrix{};
    for (int i=0;i<4;++i) {
        for (int j=0;j<4;++j) {
            N[i][j]=cold_n[i][j]+warm_n[i][j];
            Q[i][j]=cold_q[i][j]+warm_q[i][j];
        }
    }
    std::array<EdgeData,4> e;
    for (int i=0;i<4;++i) {
        const int a=i/2, b=2+i%2;
        e[i]=edge(x[a],x[b]);
        const auto [ell,n,qa,na,qb,nb]=e[i];
        const I U=right(scalar_entropy_point(right(A.eig[a]),right(B.eig[b-2])));
        matrix[i][i] = qa*Q[a][a]+qb*Q[b][b]+na*N[a][a]+nb*N[b][b]-alpha*U;
    }
    for (int i=0;i<4;++i) {
        for (int j=i;j<4;++j) {
            const int a=i/2, b=2+i%2, k=j/2, l=2+j%2;
            const I forward=Jcold[a][k]*Jcold[b][l];
            const I reverse=Jcold[k][a]*Jcold[l][b];
            const I nl=e[i].n*e[j].l, ln=e[i].l*e[j].n;
            const I cross=ga*(forward*(256*nl+16*ln)+reverse*(256*ln+16*nl));
            if (i==j) {
                matrix[i][i]=matrix[i][i]-cross;
                continue;
            }
            I entry=-cross;
            if (a==k || b==l) {
                const int v=a==k ? b : a;
                const int w=a==k ? l : k;
                const int shared=a==k ? a : b;
                const I den=sq(x[v])+x[v]*x[w]+sq(x[w]);
                const I factor=e[i].l*e[j].l/den;
                entry=entry+factor*((x[v]+x[w]+x[shared])*Q[v][w]
                       +(x[v]*x[w]+(x[v]+x[w])*x[shared])*N[v][w]);
            }
            matrix[i][j]=matrix[j][i]=entry;
        }
    }
    // Each row and each column of a contraction has squared norm at most one.
    // Each list divided by four is a convex combination of row or column masks.
    constexpr int distributions[][4] = {
        {3,3,1,1}, {0,4,0,4}, {4,4,0,0}, {0,0,4,4},
        {4,0,4,0}, {2,2,2,2}, {3,1,3,1}, {1,3,1,3}
    };
    for (const auto &distribution : distributions) {
        Matrix shifted = matrix;
        for (int i=0;i<4;++i) {
            shifted[i][i] = shifted[i][i]+distribution[i]*Wlow/4-I(1)/64;
        }
        if (positive(shifted)) return true;
    }
    return false;
}

struct Count { std::uint64_t leaves=0; int deepest=0; };

void cover(Box b, bool second_chart, Count &count, int depth=0) {
    if (check(b,second_chart)) {
        ++count.leaves;
        count.deepest=std::max(count.deepest,depth);
        return;
    }
    if (depth>=54) {
        std::cerr << "unresolved box " << second_chart;
        for (I component:b) std::cerr << " [" << double(component.lo)/scale << "," << double(component.hi)/scale << "]";
        std::cerr << "\n";
        throw std::runtime_error("depth bound");
    }
    int axis=0;
    const int weights[]={4,1,1};
    for (int j=1;j<3;++j) {
        if (weights[j]*(b[j].hi-b[j].lo)>weights[axis]*(b[axis].hi-b[axis].lo)) axis=j;
    }
    const I old=b[axis];
    const Int mid=old.lo+(old.hi-old.lo)/2;
    assert(old.lo<mid && mid<old.hi);
    b[axis]=I(old.lo,mid);
    cover(b,second_chart,count,depth+1);
    b[axis]=I(mid,old.hi);
    cover(b,second_chart,count,depth+1);
}

int main() {
    const I low=I(31)/1000, high=I(43)/100;
    const I small=mass/32, large=3*mass/7;
    assert((1+4096*low).hi < small.lo && (4096*high).lo > large.hi);
    const I gibbs=mass/9, slope=I(765)/1456;
    const I intercept=alpha*mass*logarithm(I(9)/8);
    const I small_energy=warm_cell(croot(small),croot(mass-small));
    const I large_energy=warm_cell(croot(large),croot(mass-large));
    assert((small_energy-intercept-slope*small).lo > 0);
    assert((large_energy-intercept-slope*large).lo > 0);
    assert((large_energy-slope*(large-gibbs)).lo > 0);
    std::cout << "occupation tail inequalities verified" << std::endl;
    const Box initial{I(low.lo,high.hi),I(0,scale),I(0,scale)};
    for (bool second_chart : {false,true}) {
        Count count;
        cover(initial,second_chart,count);
        std::cout << "chart " << int(second_chart)+1 << ": " << count.leaves
                  << " positive boxes, maximum depth " << count.deepest << std::endl;
    }
}
