%global real_name cuda_tileiras

%global debug_package %{nil}
%global __strip /bin/true
%global _missing_build_ids_terminate_build 0
%global _build_id_links none
%global major_package_version 13-1

Name:           %(echo %real_name | tr '_' '-')
Epoch:          1
Version:        13.5.79
Release:        1%{?dist}
Summary:        NVIDIA CUDA TileIR
License:        CUDA Toolkit
URL:            https://developer.nvidia.com/cuda-toolkit
ExclusiveArch:  x86_64 aarch64

Source0:        https://developer.download.nvidia.com/compute/cuda/redist/%{real_name}/linux-x86_64/%{real_name}-linux-x86_64-%{version}-archive.tar.xz
Source1:        https://developer.download.nvidia.com/compute/cuda/redist/%{real_name}/linux-sbsa/%{real_name}-linux-sbsa-%{version}-archive.tar.xz

Conflicts:      %{name}-%{major_package_version} < %{?epoch:%{epoch}:}%{version}-%{release}

%description
A portable, low-level tile virtual machine and instruction set that models the
GPU as a tile-based processor. Unlike the traditional SIMT machine model, Tile
IR enables native programming of hardware in terms of tiles (multi-dimensional
array fragments).

Tile IR offers a high-level yet explicit target for code generation that
abstracts away generation-specific hardware details while exposing the massive
parallelism of the GPU for next-generation compute frameworks in a stable and
versioned manner.

%prep
%ifarch x86_64
%setup -q -n %{real_name}-linux-x86_64-%{version}-archive
%endif

%ifarch aarch64
%setup -q -T -b 1 -n %{real_name}-linux-sbsa-%{version}-archive
%endif

%install
install -p -m 0755 -D bin/tileiras %{buildroot}%{_bindir}/tileiras

%files
%license LICENSE
%{_bindir}/tileiras

%changelog
* Fri Dec 11 2026 Simone Caronni <negativo17@gmail.com> - 1:13.5.79-1
- Update to 13.5.79.

* Sat Nov 28 2026 Simone Caronni <negativo17@gmail.com> - 1:13.5.37-1
- Update to 13.5.37.

* Tue Sep 29 2026 Simone Caronni <negativo17@gmail.com> - 1:13.4.59-1
- Update to 13.4.59.

* Wed Jul 22 2026 Simone Caronni <negativo17@gmail.com> - 1:13.3.36-1
- Update to 13.3.36.

* Thu Mar 19 2026 Simone Caronni <negativo17@gmail.com> - 1:13.2.51-1
- Update to 13.2.51.

* Mon Feb 02 2026 Simone Caronni <negativo17@gmail.com> - 1:13.1.80-1
- First build.
