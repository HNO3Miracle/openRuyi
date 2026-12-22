# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-hashtable
%global full_version 0.18.0
%global pkgname gix-hashtable-0.18

Name:           rust-gix-hashtable-0.18
Version:        0.18.0
Release:        %autorelease
Summary:        Rust crate "gix-hashtable"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:916cb6b2ec42ffaca624e7867bb382a4673015cb4ffcd7330b48085d02e4c615
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-hash-0.28/default) >= 0.28.0
Requires:       crate(hashbrown-0.17/inline-more) >= 0.17.1
Requires:       crate(parking-lot-0.12/default) >= 0.12.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-hashtable"

%package     -n %{name}+sha1
Summary:        Crate that provides hashtable based data structures optimized to utilize ObjectId keys - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-hashtable crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Crate that provides hashtable based data structures optimized to utilize ObjectId keys - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-hashtable crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
