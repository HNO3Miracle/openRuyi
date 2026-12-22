# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name chardetng
%global full_version 0.1.17
%global pkgname chardetng-0.1

Name:           rust-chardetng-0.1
Version:        0.1.17
Release:        %autorelease
Summary:        Rust crate "chardetng"
License:        Apache-2.0 OR MIT
URL:            https://docs.rs/chardetng/
#!RemoteAsset:  sha256:14b8f0b65b7b08ae3c8187e8d77174de20cb6777864c6b832d8ad365999cf1ea
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(encoding-rs-0.8) >= 0.8.29
Requires:       crate(memchr-2) >= 2.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/testing-only-no-semver-guarantees-do-not-use) = %{version}

%description
Source code for takopackized Rust crate "chardetng"

%package     -n %{name}+arrayvec
Summary:        Character encoding detector for legacy Web content - feature "arrayvec"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(arrayvec-0.5/default) >= 0.5.1
Provides:       crate(%{pkgname}/arrayvec) = %{version}

%description -n %{name}+arrayvec
This metapackage enables feature "arrayvec" for the Rust chardetng crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+multithreading
Summary:        Character encoding detector for legacy Web content - feature "multithreading"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/arrayvec) = %{version}
Requires:       crate(%{pkgname}/rayon) = %{version}
Provides:       crate(%{pkgname}/multithreading) = %{version}

%description -n %{name}+multithreading
This metapackage enables feature "multithreading" for the Rust chardetng crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rayon
Summary:        Character encoding detector for legacy Web content - feature "rayon"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rayon-1/default) >= 1.3.0
Provides:       crate(%{pkgname}/rayon) = %{version}

%description -n %{name}+rayon
This metapackage enables feature "rayon" for the Rust chardetng crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
