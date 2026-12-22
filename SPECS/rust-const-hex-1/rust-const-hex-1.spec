# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name const-hex
%global full_version 1.17.0
%global pkgname const-hex-1

Name:           rust-const-hex-1
Version:        1.17.0
Release:        %autorelease
Summary:        Rust crate "const-hex"
License:        MIT OR Apache-2.0
URL:            https://github.com/danipopes/const-hex
#!RemoteAsset:  sha256:3bb320cac8a0750d7f25280aa97b09c26edfe161164238ecbbb31092b079e735
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(cpufeatures-0.2/default) >= 0.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/core-error) = %{version}
Provides:       crate(%{pkgname}/force-generic) = %{version}
Provides:       crate(%{pkgname}/hex) = %{version}
Provides:       crate(%{pkgname}/nightly) = %{version}
Provides:       crate(%{pkgname}/portable-simd) = %{version}

%description
Source code for takopackized Rust crate "const-hex"

%package     -n %{name}+fuzzing
Summary:        Fast byte array to hex string conversion - feature "__fuzzing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(proptest-1) >= 1.4.0
Provides:       crate(%{pkgname}/fuzzing) = %{version}

%description -n %{name}+fuzzing
This metapackage enables feature "__fuzzing" for the Rust const-hex crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+alloc
Summary:        Fast byte array to hex string conversion - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(proptest-1/alloc) >= 1.4.0
Requires:       crate(serde-core-1/alloc) >= 1.0.0
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust const-hex crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Fast byte array to hex string conversion - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust const-hex crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Fast byte array to hex string conversion - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(proptest-1/std) >= 1.4.0
Requires:       crate(serde-core-1/std) >= 1.0.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust const-hex crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
