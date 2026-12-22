# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name faster-hex
%global full_version 2.1.0
%global pkgname faster-hex-2

Name:           rust-faster-hex-2
Version:        2.1.0
Release:        %autorelease
Summary:        Rust crate "faster-hex"
License:        MIT
URL:            https://github.com/nervosnetwork/faster-hex
#!RemoteAsset:  sha256:52094542d09210d54b87d1a7a13996182c8170cd84e7baa56b332b7ca0d7a7de
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "faster-hex"

%package     -n %{name}+alloc
Summary:        Fast, checked hex encoding and decoding with SIMD and no_std support - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(defmt-0.3/alloc) >= 0.3.0
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust faster-hex crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Fast, checked hex encoding and decoding with SIMD and no_std support - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust faster-hex crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+defmt-03
Summary:        Fast, checked hex encoding and decoding with SIMD and no_std support - feature "defmt-03" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(defmt-0.3/default) >= 0.3.0
Requires:       crate(heapless-0.9/defmt) >= 0.9.4
Provides:       crate(%{pkgname}/defmt) = %{version}
Provides:       crate(%{pkgname}/defmt-03) = %{version}

%description -n %{name}+defmt-03
This metapackage enables feature "defmt-03" for the Rust faster-hex crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "defmt" feature.

%package     -n %{name}+heapless-09
Summary:        Fast, checked hex encoding and decoding with SIMD and no_std support - feature "heapless-09"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(heapless-0.9) >= 0.9.4
Provides:       crate(%{pkgname}/heapless-09) = %{version}

%description -n %{name}+heapless-09
This metapackage enables feature "heapless-09" for the Rust faster-hex crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Fast, checked hex encoding and decoding with SIMD and no_std support - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(serde-1) >= 1.0.0
Requires:       crate(serde-1/alloc) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust faster-hex crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Fast, checked hex encoding and decoding with SIMD and no_std support - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(serde-1/std) >= 1.0.0
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust faster-hex crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
